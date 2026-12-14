from rest_framework import serializers
from .models import InternshipRequest


class InternshipRequestSerializer(serializers.ModelSerializer):
    student_username = serializers.ReadOnlyField(source='student.username')

    class Meta:
        model = InternshipRequest
        fields = [
            'id', 'student', 'student_username',
            'company_name', 'position', 'description',
            'start_date', 'duration_weeks',
            'status', 'reviewed_by', 'reviewer_comment', 'reviewed_at',
            'created_at', 'updated_at',
        ]
        read_only_fields = [
            'id', 'student', 'status',
            'reviewed_by', 'reviewer_comment', 'reviewed_at',
            'created_at', 'updated_at',
        ]