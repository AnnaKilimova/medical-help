# users/views.py
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import User
from .serializers import UserSerializer
from medical.serializers import PatientDetailSerializer
from rest_framework.generics import RetrieveAPIView


class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "doctor":
            return User.objects.all()  
        return User.objects.filter(id=user.id)  


class PatientDetailView(RetrieveAPIView):
    serializer_class = PatientDetailSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == "doctor":
            return User.objects.all()  
        return User.objects.filter(id=user.id)  
