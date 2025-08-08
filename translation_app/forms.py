from django import forms
from .models import BilingualEntry

class BilingualEntryForm(forms.ModelForm):
    """
    Form for creating and updating BilingualEntry instances.
    """
    class Meta:
        model = BilingualEntry
        fields = ['ethnic_text', 'kinh_text']
        widgets = {
            'ethnic_text': forms.Textarea(attrs={'rows': 6, 'class': 'w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500'}),
            'kinh_text': forms.Textarea(attrs={'rows': 6, 'class': 'w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500'}),
        }
        labels = {
            'ethnic_text': 'Văn bản tiếng dân tộc thiểu số',
            'kinh_text': 'Văn bản tiếng Kinh',
        }
        help_texts = {
            'ethnic_text': 'Nhập đoạn văn bản gốc từ sách song ngữ.',
            'kinh_text': 'Nhập bản dịch tương ứng sang tiếng Kinh.',
        }
