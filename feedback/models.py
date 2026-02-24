from django.db import models
from django.conf import settings


class FeedbackTicket(models.Model):
    TYPE_SUGGESTION = 'suggestion'
    TYPE_COMPLAINT = 'complaint'
    TYPE_QUESTION = 'question'
    TYPE_OTHER = 'other'
    TYPE_CHOICES = [
        (TYPE_SUGGESTION, 'Предложение'),
        (TYPE_COMPLAINT, 'Жалоба'),
        (TYPE_QUESTION, 'Вопрос'),
        (TYPE_OTHER, 'Другое'),
    ]

    STATUS_NEW = 'new'
    STATUS_IN_PROGRESS = 'in_progress'
    STATUS_RESOLVED = 'resolved'
    STATUS_CLOSED = 'closed'
    STATUS_CHOICES = [
        (STATUS_NEW, 'Новое'),
        (STATUS_IN_PROGRESS, 'В работе'),
        (STATUS_RESOLVED, 'Решено'),
        (STATUS_CLOSED, 'Закрыто'),
    ]

    ticket_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default=TYPE_QUESTION)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default=STATUS_NEW)
    message = models.TextField(verbose_name='Сообщение')
    is_anonymous = models.BooleanField(default=False)
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='feedback_tickets'
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='assigned_tickets'
    )
    admin_reply = models.TextField(blank=True, verbose_name='Ответ администратора')
    replied_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Обращение'
        verbose_name_plural = 'Обращения'
        ordering = ['-created_at']

    def __str__(self):
        author = 'Аноним' if self.is_anonymous else str(self.author)
        return f'[{self.get_ticket_type_display()}] {author} — {self.created_at:%d.%m.%Y}'
