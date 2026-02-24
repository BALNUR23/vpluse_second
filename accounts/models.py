from django.contrib.auth.models import AbstractUser
from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=150, unique=True, verbose_name='Название')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Отдел'
        verbose_name_plural = 'Отделы'
        ordering = ['name']

    def __str__(self):
        return self.name


class Position(models.Model):
    name = models.CharField(max_length=150, verbose_name='Название')
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='positions', verbose_name='Отдел'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.department})'


class User(AbstractUser):
    ROLE_INTERN = 'intern'
    ROLE_EMPLOYEE = 'employee'
    ROLE_PROJECTMANAGER = 'projectmanager'
    ROLE_ADMIN = 'admin'
    ROLE_SUPERADMIN = 'superadmin'

    ROLE_CHOICES = [
        (ROLE_INTERN, 'Стажёр'),
        (ROLE_EMPLOYEE, 'Сотрудник'),
        (ROLE_PROJECTMANAGER, 'Проект-менеджер'),
        (ROLE_ADMIN, 'Администратор'),
        (ROLE_SUPERADMIN, 'Суперадминистратор'),
    ]

    STATUS_ACTIVE = 'active'
    STATUS_BLOCKED = 'blocked'
    STATUS_CHOICES = [
        (STATUS_ACTIVE, 'Активен'),
        (STATUS_BLOCKED, 'Заблокирован'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_INTERN)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    department = models.ForeignKey(
        Department, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='employees', verbose_name='Отдел'
    )
    position = models.ForeignKey(
        Position, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='employees', verbose_name='Должность'
    )
    manager = models.ForeignKey(
        'self', on_delete=models.SET_NULL, null=True, blank=True,
        related_name='subordinates', verbose_name='Руководитель'
    )
    phone = models.CharField(max_length=30, blank=True)
    telegram = models.CharField(max_length=100, blank=True)
    # avatar убран — Pillow несовместим с Python 3.14
    hire_date = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.get_full_name()} ({self.get_role_display()})'

    @property
    def role_label(self):
        return self.get_role_display()

    @property
    def is_admin_role(self):
        return self.role in (self.ROLE_ADMIN, self.ROLE_SUPERADMIN)
