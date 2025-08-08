# --- translation_app/views.py ---
# Định nghĩa các view (API endpoint) cho ứng dụng.
# ĐÃ THÊM: View mới 'translate_word_api' để xử lý yêu cầu GET.

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.db.models import Q
import json
from django.views.decorators.csrf import csrf_exempt
from .models import Word, BilingualEntry 
from .forms import BilingualEntryForm

def index(request):
    """
    Renders the main HTML page for the translation app.
    This view is now included to match the URL configuration.
    """
    return render(request, 'translation_app/index.html')

def input_bilingual_data(request):
    """
    Handles displaying the form for bilingual data input and saving new entries.
    Also displays a list of existing bilingual entries.
    """
    if request.method == 'POST':
        form = BilingualEntryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('input_bilingual_data')
    else:
        form = BilingualEntryForm()

    entries = BilingualEntry.objects.all()

    context = {
        'form': form,
        'entries': entries,
        'page_title': 'Nhập Dữ Liệu Song Ngữ'
    }
    return render(request, 'translation_app/input_bilingual_data.html', context)

@csrf_exempt
def search_bilingual_data(request):
    """
    API endpoint to search for bilingual data across both Word and BilingualEntry models.
    The results are now mapped to a consistent structure for easier frontend handling.
    
    ĐÃ SỬA LỖI: Cập nhật logic tìm kiếm để sử dụng tham số 'lang' là 'ethnic' và 'kinh',
    phù hợp với frontend.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            query = data.get('query', '').strip()
            lang = data.get('lang', 'ethnic')

            if not query:
                return JsonResponse([], safe=False)

            results = []

            word_criteria = Q()
            if lang == 'ethnic':
                word_criteria |= Q(minority_word__icontains=query)
            elif lang == 'kinh':
                word_criteria |= Q(vietnamese_translation__icontains=query)
            else: # Search both
                word_criteria |= Q(minority_word__icontains=query) | Q(vietnamese_translation__icontains=query)

            word_objects = Word.objects.filter(word_criteria)
            for word in word_objects:
                results.append({
                    'type': 'word',
                    'ethnic_text': word.minority_word,
                    'kinh_text': word.vietnamese_translation,
                    'description': word.description,
                })

            entry_criteria = Q()
            if lang == 'ethnic':
                entry_criteria |= Q(ethnic_text__icontains=query)
            elif lang == 'kinh':
                entry_criteria |= Q(kinh_text__icontains=query)
            else: # Search both
                entry_criteria |= Q(ethnic_text__icontains=query) | Q(kinh_text__icontains=query)
            
            entry_objects = BilingualEntry.objects.filter(entry_criteria)
            for entry in entry_objects:
                results.append({
                    'type': 'entry',
                    'ethnic_text': entry.ethnic_text,
                    'kinh_text': entry.kinh_text,
                    'book_file': entry.book_file.url if entry.book_file else None,
                    'product_image': entry.product_image.url if entry.product_image else None,
                    'created_at': entry.created_at.isoformat(),
                })
            
            return JsonResponse(results, safe=False)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)


@csrf_exempt
def extract_text_api(request):
    """
    API endpoint để nhận yêu cầu POST từ ứng dụng di động, giả định trích xuất văn bản
    và trả về kết quả dịch.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text_to_translate = data.get('text', '')
            
            # Giả lập logic dịch thuật: tìm kiếm từ khóa trong cơ sở dữ liệu.
            results = Word.objects.filter(
                Q(minority_word__icontains=text_to_translate) | Q(vietnamese_translation__icontains=text_to_translate)
            ).first()

            if results:
                translated_text = results.vietnamese_translation
            else:
                translated_text = "Không tìm thấy bản dịch cho văn bản này."
            
            return JsonResponse({'translated_text': translated_text})
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Dữ liệu JSON không hợp lệ'}, status=400)
    else:
        # Nếu yêu cầu không phải là POST, trả về lỗi.
        return JsonResponse({'error': 'Chỉ chấp nhận yêu cầu POST'}, status=405)


def translate_word_api(request, query):
    """
    API endpoint mới để xử lý yêu cầu dịch thuật từ ứng dụng di động (phương thức GET).
    Tìm kiếm từ trong cơ sở dữ liệu dựa trên query từ URL.
    """
    results = Word.objects.filter(
        Q(minority_word__icontains=query) | Q(vietnamese_translation__icontains=query)
    )
    
    if not results:
        return JsonResponse([{'error': 'Không tìm thấy kết quả hoặc có lỗi xảy ra.'}], safe=False)

    response_data = []
    for word in results:
        response_data.append({
            'minority_word': word.minority_word,
            'vietnamese_translation': word.vietnamese_translation,
            'description': word.description,
        })
    
    return JsonResponse(response_data, safe=False)
