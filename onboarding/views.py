from rest_framework import viewsets, generics, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

from .models import OnboardingProgram, OnboardingDay, OnboardingAssignment, DailyReport
from .serializers import (
    OnboardingProgramSerializer, OnboardingDaySerializer,
    DailyReportSerializer, ReportReviewSerializer,
)
from accounts.permissions import IsAdminOrSuperAdmin


class OnboardingProgramViewSet(viewsets.ModelViewSet):
    queryset = OnboardingProgram.objects.prefetch_related('days').select_related('department')
    serializer_class = OnboardingProgramSerializer

    def get_permissions(self):
        if self.action in ('create', 'update', 'partial_update', 'destroy'):
            return [IsAdminOrSuperAdmin()]
        return [IsAuthenticated()]


class MyOnboardingView(generics.RetrieveAPIView):
    """Returns current user's assigned onboarding program with days."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            assignment = request.user.onboarding
            program = assignment.program
            days_data = OnboardingDaySerializer(
                program.days.all(), many=True, context={'request': request}
            ).data
            reports = DailyReport.objects.filter(user=request.user)
            report_map = {r.onboarding_day_id: DailyReportSerializer(r).data for r in reports}
            return Response({
                'program': OnboardingProgramSerializer(program, context={'request': request}).data,
                'days': days_data,
                'reports': report_map,
            })
        except OnboardingAssignment.DoesNotExist:
            return Response({'detail': 'Онбординг не назначен.'}, status=404)


class DailyReportViewSet(viewsets.ModelViewSet):
    serializer_class = DailyReportSerializer

    def get_permissions(self):
        return [IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        if user.role in ('admin', 'superadmin'):
            return DailyReport.objects.select_related('user', 'onboarding_day').all()
        return DailyReport.objects.filter(user=user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=['post'], permission_classes=[IsAdminOrSuperAdmin])
    def review(self, request, pk=None):
        report = self.get_object()
        serializer = ReportReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        report.status = serializer.validated_data['status']
        report.reviewer_comment = serializer.validated_data.get('comment', '')
        report.reviewer = request.user
        report.reviewed_at = timezone.now()
        report.save()
        return Response(DailyReportSerializer(report).data)
