# translation_app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # URL cho trang dịch thuật chính
    path('', views.index, name='index'),

    # URL cho trang nhập liệu song ngữ
    path('input-data/', views.input_bilingual_data, name='input_bilingual_data'),

    # URL API mới cho chức năng tìm kiếm
    path('api/search/', views.search_bilingual_data, name='search_bilingual_data'),
]
