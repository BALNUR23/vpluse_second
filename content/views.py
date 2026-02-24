from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Regulation, Instruction
from .serializers import RegulationSerializer, InstructionSerializer
from accounts.permissions import IsAdminOrSuperAdmin


class RegulationViewSet(viewsets.ModelViewSet):
    serializer_class = RegulationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['department', 'doc_type', 'is_published']
    search_fields = ['title', 'description']

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = Regulation.objects.select_related('department', 'author')
        if self.request.user.role not in ('admin', 'superadmin'):
            qs = qs.filter(is_published=True)
        return qs


class InstructionViewSet(viewsets.ModelViewSet):
    serializer_class = InstructionSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['question', 'answer', 'category']

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [IsAuthenticated()]

    def get_queryset(self):
        qs = Instruction.objects.all()
        if self.request.user.role not in ('admin', 'superadmin'):
            qs = qs.filter(is_published=True)
        return qs
