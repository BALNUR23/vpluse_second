from django.contrib import admin
from .models import News, AuditLog


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_published', 'author', 'created_at']
    list_filter = ['is_published', 'category']
    search_fields = ['title']


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'model_name', 'created_at']
    list_filter = ['model_name']
    readonly_fields = ['user', 'action', 'model_name', 'object_id', 'detail', 'ip_address', 'created_at']
