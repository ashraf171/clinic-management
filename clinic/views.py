from django.shortcuts import render
from .models import Patient,Doctor,Appointment,Prescription
from .serializers import PatientSerializer,DoctorSerializer,AppointmentSerializer,PrescriptionSerializer
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
# Create your views here.
class StandardPagination(PageNumberPagination):
    page_size = 10


class PatientViewSet(viewsets.ModelViewSet):
    queryset=Patient.objects.all()
    serializer_class=PatientSerializer
    permission_classes=[IsAuthenticated]

class DoctorViewSet(viewsets.ModelViewSet):
    queryset=Doctor.objects.all()
    serializer_class=DoctorSerializer
    permission_classes=[IsAuthenticated]

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset=Appointment.objects.all()
    serializer_class=AppointmentSerializer
    permission_classes=[IsAuthenticated]
    pagination_class=StandardPagination


class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset=Prescription.objects.all()
    serializer_class=PrescriptionSerializer
    permission_classes=[IsAuthenticated]