from django.db import models
from django.conf import settings


class OnboardingProgram(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название программы')
    department = models.ForeignKey(
        'accounts.Department', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='onboarding_programs'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Программа онбординга'
        verbose_name_plural = 'Программы онбординга'

    def __str__(self):
        return self.name


class OnboardingDay(models.Model):
    program = models.ForeignKey(OnboardingProgram, on_delete=models.CASCADE, related_name='days')
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    stage = models.CharField(max_length=255, blank=True)
    deadline_hour = models.TimeField(null=True, blank=True)
    goals = models.JSONField(default=list, blank=True)
    instructions = models.TextField(blank=True)
    docs = models.JSONField(default=list, blank=True)

    class Meta:
        verbose_name = 'День онбординга'
        verbose_name_plural = 'Дни онбординга'
        ordering = ['day_number']
        unique_together = ['program', 'day_number']

    def __str__(self):
        return f'{self.program} — День {self.day_number}: {self.title}'


class OnboardingAssignment(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='onboarding')
    program = models.ForeignKey(OnboardingProgram, on_delete=models.CASCADE, related_name='assignments')
    assigned_at = models.DateTimeField(auto_now_add=True)
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='assigned_onboardings'
    )

    class Meta:
        verbose_name = 'Назначение онбординга'

    def __str__(self):
        return f'{self.user} → {self.program}'


class DailyReport(models.Model):
    STATUS_DRAFT = 'draft'
    STATUS_SENT = 'sent'
    STATUS_ACCEPTED = 'accepted'
    STATUS_REWORK = 'rework'
    STATUS_REJECTED = 'rejected'

    STATUS_CHOICES = [
        (STATUS_DRAFT, 'Черновик'),
        (STATUS_SENT, 'Отправлен'),
        (STATUS_ACCEPTED, 'Принят'),
        (STATUS_REWORK, 'На доработке'),
        (STATUS_REJECTED, 'Отклонён'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='daily_reports')
    onboarding_day = models.ForeignKey(OnboardingDay, on_delete=models.CASCADE, related_name='reports')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    did = models.TextField(blank=True, verbose_name='Что сделал')
    will_do = models.TextField(blank=True, verbose_name='Что буду делать')
    blockers = models.TextField(blank=True, verbose_name='Блокеры')
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_reports'
    )
    reviewer_comment = models.TextField(blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Ежедневный отчёт'
        verbose_name_plural = 'Ежедневные отчёты'
        unique_together = ['user', 'onboarding_day']
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user} — День {self.onboarding_day.day_number} ({self.get_status_display()})'
