from django.contrib import admin
from .models import Regulation, Instruction


@admin.register(Regulation)
class RegulationAdmin(admin.ModelAdmin):
    list_display = ['title', 'doc_type', 'department', 'is_published', 'created_at']
    list_filter = ['doc_type', 'is_published', 'department']
    search_fields = ['title']


@admin.register(Instruction)
class InstructionAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_published']
    list_filter = ['category', 'is_published']
