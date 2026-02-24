from rest_framework import serializers
from .models import WorkSchedule, UserSchedule, Holiday


class WorkScheduleSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)

    class Meta:
        model = WorkSchedule
        fields = [
            'id', 'name', 'description', 'work_days',
            'start_time', 'end_time', 'break_minutes',
            'department', 'department_name', 'created_at',
        ]


class UserScheduleSerializer(serializers.ModelSerializer):
    schedule_name = serializers.CharField(source='schedule.name', read_only=True)
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)

    class Meta:
        model = UserSchedule
        fields = [
            'id', 'user', 'user_name', 'schedule', 'schedule_name',
            'date_from', 'date_to', 'assigned_by', 'created_at',
        ]
        read_only_fields = ['assigned_by']

    def create(self, validated_data):
        validated_data['assigned_by'] = self.context['request'].user
        return super().create(validated_data)


class HolidaySerializer(serializers.ModelSerializer):
    class Meta:
        model = Holiday
        fields = ['id', 'date', 'name', 'is_working', 'year']
