from rest_framework import serializers
from django.utils import timezone
from .models import FeedbackTicket


class FeedbackTicketSerializer(serializers.ModelSerializer):
    author_name = serializers.SerializerMethodField()
    type_label = serializers.CharField(source='get_ticket_type_display', read_only=True)
    status_label = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = FeedbackTicket
        fields = [
            'id', 'ticket_type', 'type_label', 'status', 'status_label',
            'message', 'is_anonymous', 'author', 'author_name',
            'assigned_to', 'admin_reply', 'replied_at',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['author', 'replied_at', 'created_at', 'updated_at']

    def get_author_name(self, obj):
        if obj.is_anonymous:
            return 'Аноним'
        return obj.author.get_full_name() if obj.author else '—'

    def create(self, validated_data):
        user = self.context['request'].user
        validated_data['author'] = None if validated_data.get('is_anonymous') else user
        return super().create(validated_data)


class FeedbackReplySerializer(serializers.Serializer):
    reply = serializers.CharField()
    status = serializers.ChoiceField(
        choices=['in_progress', 'resolved', 'closed'],
        required=False, default='resolved'
    )
