from django.db import models
class Word(models.Model):
    """
    Mô hình lưu trữ một từ vựng và bản dịch của nó.
    """
    minority_word = models.CharField(max_length=255, verbose_name="Từ tiếng Cok")
    vietnamese_translation = models.CharField(max_length=255, verbose_name="Dịch sang tiếng Việt")
    description = models.TextField(blank=True, verbose_name="Mô tả / Ví dụ")

    class Meta:
        verbose_name = "Từ vựng"
        verbose_name_plural = "Từ vựng"

    def __str__(self):
        return f"{self.minority_word} -> {self.vietnamese_translation}"
class BilingualEntry(models.Model):
    """
    Model để lưu trữ các cặp văn bản: tiếng dân tộc thiểu số và tiếng Kinh.
    """
    ethnic_text = models.TextField(
        verbose_name="Văn bản tiếng dân tộc thiểu số",
        help_text="Nhập văn bản gốc bằng tiếng dân tộc thiểu số."
    )
    kinh_text = models.TextField(
        verbose_name="Văn bản tiếng Kinh",
        help_text="Nhập bản dịch tương ứng bằng tiếng Kinh."
    )
    book_file = models.FileField(
        upload_to='books/',
        blank=True,
        null=True,
        verbose_name="Sách (PDF)",
        help_text="Tải lên tệp PDF của sách sản phẩm."
    )
    product_image = models.ImageField(
        upload_to='product_images/',
        blank=True,
        null=True,
        verbose_name="Hình ảnh sản phẩm",
        help_text="Tải lên hình ảnh minh họa sản phẩm."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mục song ngữ"
        verbose_name_plural = "Các mục song ngữ"
        ordering = ['-created_at'] # Sắp xếp theo ngày tạo, mới nhất lên trước

    def __str__(self):
        """
        Biểu diễn chuỗi của instance model.
        """
        return f"Mục {self.id}: {self.ethnic_text[:50]}..." # Hiển thị 50 ký tự đầu của văn bản
