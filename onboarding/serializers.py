from rest_framework import serializers
from .models import OnboardingProgram, OnboardingDay, OnboardingAssignment, DailyReport


class OnboardingDaySerializer(serializers.ModelSerializer):
    class Meta:
        model = OnboardingDay
        fields = ['id', 'program', 'day_number', 'title', 'stage', 'deadline_hour', 'goals', 'instructions', 'docs']


class OnboardingProgramSerializer(serializers.ModelSerializer):
    days = OnboardingDaySerializer(many=True, read_only=True)
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = OnboardingProgram
        fields = ['id', 'name', 'department', 'department_name', 'is_active', 'days', 'created_at']


class DailyReportSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    day_number = serializers.IntegerField(source='onboarding_day.day_number', read_only=True)
    day_title = serializers.CharField(source='onboarding_day.title', read_only=True)
    status_label = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = DailyReport
        fields = [
            'id', 'user', 'user_name', 'onboarding_day', 'day_number', 'day_title',
            'status', 'status_label', 'did', 'will_do', 'blockers',
            'reviewer', 'reviewer_comment', 'reviewed_at', 'created_at', 'updated_at',
        ]
        read_only_fields = ['user', 'reviewer', 'reviewed_at', 'status_label']


class ReportReviewSerializer(serializers.Serializer):
    status = serializers.ChoiceField(choices=['accepted', 'rework', 'rejected'])
    comment = serializers.CharField(required=False, allow_blank=True)
