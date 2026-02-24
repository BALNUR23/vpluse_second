from django.db import models
from django.conf import settings


class Regulation(models.Model):
    TYPE_PDF = 'pdf'
    TYPE_DOCX = 'docx'
    TYPE_LINK = 'link'
    TYPE_CHOICES = [
        (TYPE_PDF, 'PDF'),
        (TYPE_DOCX, 'DOCX'),
        (TYPE_LINK, 'Ссылка'),
    ]

    title = models.CharField(max_length=255, verbose_name='Название')
    description = models.TextField(blank=True)
    doc_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default=TYPE_PDF)
    file_url = models.URLField(blank=True, verbose_name='Ссылка на файл')
    department = models.ForeignKey(
        'accounts.Department', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='regulations'
    )
    is_published = models.BooleanField(default=True)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='regulations'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Регламент'
        verbose_name_plural = 'Регламенты'
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class Instruction(models.Model):
    question = models.CharField(max_length=500, verbose_name='Вопрос / Тема')
    answer = models.TextField(verbose_name='Ответ')
    category = models.CharField(max_length=100, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Инструкция'
        verbose_name_plural = 'Инструкции'
        ordering = ['order', 'category']

    def __str__(self):
        return self.question
