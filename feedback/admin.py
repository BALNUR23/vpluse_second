from django.contrib import admin
from .models import FeedbackTicket


@admin.register(FeedbackTicket)
class FeedbackTicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_type', 'status', 'is_anonymous', 'author', 'created_at']
    list_filter = ['ticket_type', 'status', 'is_anonymous']
    search_fields = ['message']
    readonly_fields = ['created_at', 'updated_at']
