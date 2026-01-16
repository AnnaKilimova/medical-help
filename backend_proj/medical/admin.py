from django.contrib import admin
from .models import MedicalRecord

    
@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "short_diagnosis", "created_at")
    search_fields = ("patient__username", "diagnosis")
    
    def short_diagnosis(self, obj):
        return obj.diagnosis[:40] + "..." if len(obj.diagnosis) > 40 else obj.diagnosis

    short_diagnosis.short_description = "Diagnosis"


