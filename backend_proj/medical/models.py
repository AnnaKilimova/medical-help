from django.conf import settings
from django.db import models

User = settings.AUTH_USER_MODEL

class MedicalRecord(models.Model):
    patient = models.ForeignKey(User, on_delete=models.CASCADE)
    diagnosis = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        permissions = [
            ('confirm_the_diagnosis', "Can confirm the diagnosis"), # doctor
            ('can_close_the_appointment', "Can close the appointment"), # doctor
            ('can_cancel_the_appointment', "Can cancel the appointment"), # patient
        ]

