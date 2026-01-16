from django.urls import path
from .views import UserListView, PatientDetailView

urlpatterns = [
    path('users/', UserListView.as_view()),
    path('users/<int:pk>/', PatientDetailView.as_view()),
]


