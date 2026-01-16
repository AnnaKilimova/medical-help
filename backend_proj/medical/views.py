from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import ListAPIView

from .models import MedicalRecord
from .serializers import MedicalRecordSerializer
from users.permissions import IsDoctor


class MedicalRecordViewSet(ModelViewSet):
    queryset = MedicalRecord.objects.none()

    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "doctor":
            return MedicalRecord.objects.all()
        return MedicalRecord.objects.filter(patient=user)

    def perform_create(self, serializer):
        # пациент всегда может создать запись ТОЛЬКО себе
        serializer.save(patient=self.request.user)


class PatientRecordsView(ListAPIView):
    """
    Отдаёт записи конкретного пациента.
    Доступ ТОЛЬКО у доктора.
    """
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsDoctor]

    def get_queryset(self):
        patient_id = self.kwargs["patient_id"]
        return MedicalRecord.objects.filter(patient_id=patient_id)


