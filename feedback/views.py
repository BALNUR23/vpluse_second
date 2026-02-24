from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
from .models import FeedbackTicket
from .serializers import FeedbackTicketSerializer, FeedbackReplySerializer
from accounts.permissions import IsAdminOrSuperAdmin


class FeedbackTicketViewSet(viewsets.ModelViewSet):
    serializer_class = FeedbackTicketSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['ticket_type', 'status']
    search_fields = ['message']
    ordering_fields = ['created_at', 'status']
    ordering = ['-created_at']

    def get_permissions(self):
        return [IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        if user.role in ('admin', 'superadmin'):
            return FeedbackTicket.objects.select_related('author', 'assigned_to').all()
        # Regular users see only their own tickets
        return FeedbackTicket.objects.filter(author=user)

    @action(detail=True, methods=['post'], permission_classes=[IsAdminOrSuperAdmin])
    def reply(self, request, pk=None):
        ticket = self.get_object()
        serializer = FeedbackReplySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ticket.admin_reply = serializer.validated_data['reply']
        ticket.status = serializer.validated_data.get('status', 'resolved')
        ticket.replied_at = timezone.now()
        ticket.assigned_to = request.user
        ticket.save()
        return Response(FeedbackTicketSerializer(ticket, context={'request': request}).data)
