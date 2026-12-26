from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import StudentProfile, InternshipRequest
from .serializers import StudentProfileSerializer, InternshipRequestSerializer


class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.select_related('user').order_by('id')
    serializer_class = StudentProfileSerializer


class InternshipRequestViewSet(viewsets.ModelViewSet):
    queryset = InternshipRequest.objects.select_related('student__user').order_by('id')
    serializer_class = InternshipRequestSerializer

    def _set_status(self, new_status, message):
        internship_req = self.get_object()
        internship_req.status = new_status
        internship_req.save()
        serializer = self.get_serializer(internship_req)
        return Response({"message": message, "data": serializer.data},
                        status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], url_path='approve')
    def approve_request(self, request, pk=None):
        return self._set_status('APPROVED', "Internship request successfully approved.")

    @action(detail=True, methods=['post'], url_path='reject')
    def reject_request(self, request, pk=None):
        return self._set_status('REJECTED', "Internship request successfully rejected.")