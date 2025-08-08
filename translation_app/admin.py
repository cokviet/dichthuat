from django.contrib import admin
from .models import Word
from .models import BilingualEntry

@admin.register(Word)
class WordAdmin(admin.ModelAdmin):
    list_display = ('minority_word', 'vietnamese_translation')
    search_fields = ('minority_word', 'vietnamese_translation')
@admin.register(BilingualEntry)
class BilingualEntryAdmin(admin.ModelAdmin):
    """
    Tùy chỉnh giao diện admin cho model BilingualEntry.
    """
    list_display = ('ethnic_text', 'kinh_text', 'book_file', 'product_image', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('ethnic_text', 'kinh_text')
    ordering = ('-created_at',)
    fields = ('ethnic_text', 'kinh_text', 'book_file', 'product_image')
