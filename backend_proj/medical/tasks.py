from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import MedicalRecord
from django.contrib.auth import get_user_model

User = get_user_model()


@shared_task
def notify_doctor(record_id):
    try:
        record = MedicalRecord.objects.get(id=record_id)
    except MedicalRecord.DoesNotExist:
        return "Record not found"
    
    doctor = User.objects.filter(role="doctor").first()

    if not doctor or not doctor.email:
        return "Doctor or doctor email not found"
    
    send_mail(
        subject="New medical record created",
        message=(
            f'A new medical record has been created. \n\n'
            f"Patient: {record.patient.username}\n"
            f"Diagnosis: {record.diagnosis}"            
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[doctor.email],
        fail_silently=False,
    )
    
    return f"Doctor notified about record {record_id}"











