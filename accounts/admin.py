from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Department, Position


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'created_at']
    list_filter = ['department']
    search_fields = ['name']


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'get_full_name', 'role', 'status', 'department', 'position', 'date_joined']
    list_filter = ['role', 'status', 'department']
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering = ['-date_joined']

    fieldsets = UserAdmin.fieldsets + (
        ('Роль и статус', {'fields': ('role', 'status')}),
        ('Организация', {'fields': ('department', 'position', 'manager', 'hire_date')}),
        ('Контакты', {'fields': ('phone', 'telegram', 'avatar')}),
    )
