from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import serializers, viewsets, status
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAdminUser, BasePermission, SAFE_METHODS
from rest_framework.response import Response
from .models import StudentProfile, InternshipRequest


# ---------- Serializers ----------

class StudentProfileSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source='user.get_full_name', read_only=True)
    email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = StudentProfile
        fields = ['id', 'user', 'student_id', 'full_name', 'email', 'gpa', 'major']
        extra_kwargs = {'user': {'write_only': True}}

    def validate_user(self, value):
        if value != self.context['request'].user:
            raise serializers.ValidationError("You can only use your own user account.")
        return value

    def validate_gpa(self, value):
        if value < 2.00:
            raise serializers.ValidationError(
                "GPA must be at least 2.00 to apply for an internship.")
        return value


# Challenge A: writable nested serializer
class StudentNestedSerializer(StudentProfileSerializer):
    class Meta:
        model = StudentProfile
        fields = ['id', 'student_id', 'full_name', 'email', 'gpa', 'major']
        extra_kwargs = {'student_id': {'validators': []}}

    def validate_student_id(self, value):
        user = self.context['request'].user
        if StudentProfile.objects.filter(student_id=value).exclude(user=user).exists():
            raise serializers.ValidationError("This student ID is already used.")
        return value


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(read_only=True)
    student_detail = StudentNestedSerializer(source='student', required=False)

    class Meta:
        model = InternshipRequest
        fields = ['id', 'student', 'student_detail', 'company_name', 'position',
                  'start_date', 'end_date', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']

    def validate(self, data):
        start_date = data.get('start_date', getattr(self.instance, 'start_date', None))
        end_date = data.get('end_date', getattr(self.instance, 'end_date', None))
        if start_date and end_date and end_date <= start_date:
            raise serializers.ValidationError(
                {"end_date": "End date must be strictly after the start date."})
        return data

    def _save_profile(self, profile, values):
        for field, value in values.items():
            setattr(profile, field, value)
        profile.save()

    @transaction.atomic
    def create(self, validated_data):
        values = validated_data.pop('student', None)
        user = self.context['request'].user
        profile = StudentProfile.objects.filter(user=user).first()

        if profile is None:
            if not values:
                raise serializers.ValidationError(
                    {"student_detail": "Send your student details to create a profile."})
            profile = StudentProfile.objects.create(user=user, **values)
        elif values:
            self._save_profile(profile, values)

        return InternshipRequest.objects.create(student=profile, **validated_data)

    @transaction.atomic
    def update(self, instance, validated_data):
        values = validated_data.pop('student', None)
        if values:
            self._save_profile(instance.student, values)
        return super().update(instance, validated_data)


# ---------- Challenge C: permission ----------

class IsStudentOrReadOnly(BasePermission):
    """Logged-in users can read. Only the owner can change a record."""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        owner = obj.user if hasattr(obj, 'user') else obj.student.user
        return owner == request.user


# ---------- ViewSets ----------

class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.select_related('user').order_by('id')
    serializer_class = StudentProfileSerializer
    permission_classes = [IsStudentOrReadOnly]


class InternshipRequestViewSet(viewsets.ModelViewSet):
    queryset = InternshipRequest.objects.select_related('student__user').order_by('id')
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsStudentOrReadOnly]

    # Challenge B: search and filter
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['status']
    search_fields = ['company_name']

    def _set_status(self, new_status, message):
        internship_req = self.get_object()
        internship_req.status = new_status
        internship_req.save()
        serializer = self.get_serializer(internship_req)
        return Response({"message": message, "data": serializer.data},
                        status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='approve',
            permission_classes=[IsAdminUser])
    def approve_request(self, request, pk=None):
        return self._set_status('APPROVED', "Internship request successfully approved.")

    @action(detail=True, methods=['post'], url_path='reject',
            permission_classes=[IsAdminUser])
    def reject_request(self, request, pk=None):
        return self._set_status('REJECTED', "Internship request successfully rejected.")