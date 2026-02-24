from rest_framework import viewsets, permissions, filters
from .models import News, AuditLog
from .serializers import NewsSerializer, AuditLogSerializer
from accounts.permissions import IsAdminOrSuperAdmin, IsSuperAdmin


class NewsViewSet(viewsets.ModelViewSet):
    queryset = News.objects.filter(is_published=True).select_related('author')
    serializer_class = NewsSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'category']

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = News.objects.select_related('author')
        if self.request.user.role not in ('admin', 'superadmin'):
            qs = qs.filter(is_published=True)
        return qs


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.select_related('user').all()
    serializer_class = AuditLogSerializer
    permission_classes = [IsSuperAdmin]
    filter_backends = [filters.SearchFilter]
    search_fields = ['action', 'user__first_name', 'user__last_name']
