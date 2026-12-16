from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import serializers

from .models import InternshipRequest

User = get_user_model()


# Challenge A: nested student output
class StudentNestedSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ['username', 'email', 'role']

    def get_role(self, obj):
        group = obj.groups.first()
        if group:
            return group.name
        return 'Superuser' if obj.is_superuser else None


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentNestedSerializer(read_only=True)
    end_date = serializers.SerializerMethodField()

    class Meta:
        model = InternshipRequest
        fields = [
            'id', 'student',
            'company_name', 'position', 'description',
            'start_date', 'duration_weeks', 'end_date',
            'status',
            'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']

    # computed from start_date + duration_weeks (the model has no end_date column)
    def get_end_date(self, obj):
        if obj.start_date:
            return obj.start_date + timedelta(weeks=obj.duration_weeks)
        return None

    def validate_start_date(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError('start_date cannot be in the past.')
        return value

    # Challenge C: start_date must be strictly earlier than end_date
    def validate(self, data):
        start = data.get('start_date', getattr(self.instance, 'start_date', None))
        weeks = data.get('duration_weeks', getattr(self.instance, 'duration_weeks', None))
        end = self.initial_data.get('end_date')

        if end:
            end = serializers.DateField().to_internal_value(end)
        elif start and weeks:
            end = start + timedelta(weeks=weeks)

        if start and end and start >= end:
            raise serializers.ValidationError(
                {'end_date': 'start_date must be strictly earlier than end_date.'})
        return data