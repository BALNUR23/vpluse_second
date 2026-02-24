from django.contrib import admin
from .models import OnboardingProgram, OnboardingDay, OnboardingAssignment, DailyReport


class OnboardingDayInline(admin.TabularInline):
    model = OnboardingDay
    extra = 0


@admin.register(OnboardingProgram)
class OnboardingProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'is_active', 'created_at']
    inlines = [OnboardingDayInline]


@admin.register(OnboardingAssignment)
class OnboardingAssignmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'program', 'assigned_at', 'assigned_by']


@admin.register(DailyReport)
class DailyReportAdmin(admin.ModelAdmin):
    list_display = ['user', 'onboarding_day', 'status', 'created_at']
    list_filter = ['status']
