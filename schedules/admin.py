from django.contrib import admin
from .models import WorkSchedule, UserSchedule, Holiday


@admin.register(WorkSchedule)
class WorkScheduleAdmin(admin.ModelAdmin):
    list_display = ['name', 'start_time', 'end_time', 'department']


@admin.register(UserSchedule)
class UserScheduleAdmin(admin.ModelAdmin):
    list_display = ['user', 'schedule', 'date_from', 'date_to']
    list_filter = ['schedule']


@admin.register(Holiday)
class HolidayAdmin(admin.ModelAdmin):
    list_display = ['date', 'name', 'is_working', 'year']
    list_filter = ['year', 'is_working']
