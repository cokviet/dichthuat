# api_extraction/views.py

import os
import json
import google.generativeai as genai
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

# Cấu hình khóa API Gemini từ Django settings
# Lấy khóa API từ settings.py một cách an toàn
try:
    gemini_api_key = settings.GEMINI_API_KEY
    if gemini_api_key:
        genai.configure(api_key=gemini_api_key)
    else:
        print("Warning: GEMINI_API_KEY not found in settings. Translation API will not work.")
except AttributeError:
    print("Warning: GEMINI_API_KEY setting is not defined. Translation API will not work.")
    gemini_api_key = None

@csrf_exempt
@require_POST
def translate_text(request):
    """
    Xử lý yêu cầu dịch thuật từ frontend.
    Dự kiến nhận một payload JSON với trường 'text'.
    """
    if request.content_type != 'application/json':
        return JsonResponse({"error": "Request must be JSON"}, status=400)

    try:
        data = json.loads(request.body)
        input_text = data.get('text')

        if not input_text:
            return JsonResponse({"error": "Missing 'text' in request body"}, status=400)

        prompt = f"Dịch đoạn văn sau từ tiếng dân tộc thiểu số sang tiếng Kinh: \n\n{input_text}"

        if gemini_api_key:
            try:
                model = genai.GenerativeModel('gemini-2.0-flash')
                response = model.generate_content(prompt)
                translated_text = response.text
            except Exception as e:
                print(f"Error calling Gemini API: {e}")
                return JsonResponse({"error": "Failed to call translation service", "details": str(e)}, status=500)
        else:
            translated_text = f"Đây là bản dịch giả định của: '{input_text}' sang tiếng Kinh (API Key không được cấu hình)."
            print("Warning: GEMINI_API_KEY not set. Using mock translation.")

        return JsonResponse({"translatedText": translated_text})

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON format"}, status=400)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return JsonResponse({"error": "An unexpected error occurred", "details": str(e)}, status=500)
