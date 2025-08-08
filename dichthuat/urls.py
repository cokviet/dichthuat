# --- dichthuat/urls.py ---
# Cấu hình các đường dẫn URL chính của dự án.
# ĐÃ SỬA: Thêm đường dẫn URL cho tất cả các view.

from django.contrib import admin
from django.urls import path, include # Đã thêm 'include'
from translation_app.views import index, input_bilingual_data, search_bilingual_data, extract_text_api, translate_word_api

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),  # Đường dẫn cho trang chủ
    path('input/', input_bilingual_data, name='input_bilingual_data'), # Đường dẫn cho trang nhập liệu
    path('api/search/', search_bilingual_data, name='search_bilingual_data'), # Đường dẫn cho API tìm kiếm
    path('api/extract-text/', extract_text_api, name='extract_text_api'), # Đường dẫn cho API trích xuất/dịch (từ khóa)
    path('api/translate/<str:query>/', translate_word_api, name='translate_word_api'), # ĐÃ THÊM: Đường dẫn mới cho GET request từ ứng dụng di động
    path('api/image-extraction/', include('api_extraction.urls')), # Đã thêm URL của ứng dụng api_extraction
]