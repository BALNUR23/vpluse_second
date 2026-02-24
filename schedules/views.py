from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import WorkSchedule, UserSchedule, Holiday
from .serializers import WorkScheduleSerializer, UserScheduleSerializer, HolidaySerializer
from accounts.permissions import IsAdminOrSuperAdmin


class WorkScheduleViewSet(viewsets.ModelViewSet):
    queryset = WorkSchedule.objects.select_related('department').all()
    serializer_class = WorkScheduleSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['department']

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [IsAuthenticated()]


class UserScheduleViewSet(viewsets.ModelViewSet):
    serializer_class = UserScheduleSerializer
    permission_classes = [IsAdminOrSuperAdmin]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['user', 'schedule']

    def get_queryset(self):
        return UserSchedule.objects.select_related('user', 'schedule', 'assigned_by').all()

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated], url_path='mine')
    def mine(self, request):
        qs = UserSchedule.objects.filter(user=request.user).select_related('schedule').order_by('-date_from')
        return Response(UserScheduleSerializer(qs, many=True, context={'request': request}).data)


class HolidayViewSet(viewsets.ModelViewSet):
    queryset = Holiday.objects.all()
    serializer_class = HolidaySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['year']

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [IsAuthenticated()]
