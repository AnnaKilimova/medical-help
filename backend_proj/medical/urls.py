from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import MedicalRecordViewSet, PatientRecordsView

router = DefaultRouter()
router.register("records", MedicalRecordViewSet)

urlpatterns = router.urls + [
    path("records/patient/<int:patient_id>/", PatientRecordsView.as_view()),
]