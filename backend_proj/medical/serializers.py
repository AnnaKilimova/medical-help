from rest_framework import serializers
from .models import MedicalRecord
from users.models import User


class MedicalRecordSerializer(serializers.ModelSerializer):
        class Meta:
            model = MedicalRecord
            fields = '__all__'

class PatientDetailSerializer(serializers.ModelSerializer):
    records = MedicalRecordSerializer(source='medicalrecord_set', many=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'records']
        
        
