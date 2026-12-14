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
            'status', 'reviewed_by', 'reviewer_comment', 'reviewed_at',
            'created_at', 'updated_at',
        ]
        read_only_fields = [
            'id', 'status',
            'reviewed_by', 'reviewer_comment', 'reviewed_at',
            'created_at', 'updated_at',
        ]

    # computed from start_date + duration_weeks (the model has no end_date column)
    def get_end_date(self, obj):
        if obj.start_date:
            return obj.start_date + timedelta(weeks=obj.duration_weeks)
        return None

    # Challenge C: date validation
    def validate_start_date(self, value):
        if value and value < timezone.localdate():
            raise serializers.ValidationError("start_date cannot be in the past.")
        return value