from django.db import models
from django.conf import settings


class WorkSchedule(models.Model):
    """Шаблон рабочего графика (типовой)."""
    name = models.CharField(max_length=200, verbose_name='Название графика')
    description = models.TextField(blank=True)
    work_days = models.JSONField(default=list, help_text='Список рабочих дней: ["mon","tue","wed","thu","fri"]')
    start_time = models.TimeField(verbose_name='Начало рабочего дня')
    end_time = models.TimeField(verbose_name='Конец рабочего дня')
    break_minutes = models.PositiveIntegerField(default=60, verbose_name='Перерыв (мин)')
    department = models.ForeignKey(
        'accounts.Department', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='schedules'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'График работы'
        verbose_name_plural = 'Графики работы'
        ordering = ['name']

    def __str__(self):
        return self.name


class UserSchedule(models.Model):
    """Назначение графика конкретному пользователю."""
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='schedule_assignments'
    )
    schedule = models.ForeignKey(WorkSchedule, on_delete=models.CASCADE, related_name='assignments')
    date_from = models.DateField()
    date_to = models.DateField(null=True, blank=True)
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='given_schedules'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Назначенный график'
        verbose_name_plural = 'Назначенные графики'
        ordering = ['-date_from']

    def __str__(self):
        return f'{self.user} — {self.schedule} с {self.date_from}'


class Holiday(models.Model):
    """Праздничные и нерабочие дни."""
    date = models.DateField(unique=True, verbose_name='Дата')
    name = models.CharField(max_length=200, verbose_name='Название')
    is_working = models.BooleanField(default=False, verbose_name='Рабочий день')
    year = models.PositiveIntegerField(verbose_name='Год')

    class Meta:
        verbose_name = 'Праздничный день'
        verbose_name_plural = 'Праздничные дни'
        ordering = ['date']

    def __str__(self):
        return f'{self.date} — {self.name}'
