from django.contrib import admin
from .models import Patient,Doctor,Prescription,Appointment
# Register your models here.
admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Prescription)
admin.site.register(Appointment)
