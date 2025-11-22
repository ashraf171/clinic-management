from django.db import models

# Create your models here.

from django.core.exceptions import ValidationError
from django.utils import timezone

# Create your models here.


GENDER_CHOICES = (
    ("male", "Male"),
    ("female", "Female"),
)

# Create your models here.
class Patient(models.Model):
    full_name=models.CharField(max_length=150,db_index=True)
    birth_date=models.DateField()
    phone_number=models.CharField(max_length=13,default="+963")
    medical_history=models.TextField()
    register_date=models.DateTimeField(auto_now_add=True)
    gender=models.CharField(max_length=6,choices=GENDER_CHOICES)

    def __str__(self):
        return self.full_name
SPECIALTY_CHOICES = (
    ("dermatology", "جلدية"),
    ("pediatrics", "أطفال"),
    ("cardiology", "قلبية"),
    ("dentistry", "أسنان"),
    ("orthopedics", "عظمية"),
    ("neurology", "أعصاب"),
)

    
class Doctor(models.Model):
    full_name=models.CharField(max_length=150,db_index=True)
    specialty = models.CharField(max_length=20, choices=SPECIALTY_CHOICES)
    years_of_experience=models.IntegerField(default=0)
    bio=models.TextField()
    available_days=models.JSONField(default=list)
    available_from=models.TimeField()
    available_to=models.TimeField()

    def __str__(self):
        return self.full_name
    
STATUS_CHOICES = (
    ("pending", "Pending"),
    ("confirmed", "Confirmed"),
    ("cancelled", "Cancelled"),
    ("completed", "Completed"),
)

class Appointment(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='appointments')
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name="appointments")
    appointment_date=models.DateTimeField()
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default="pending")

    def __str__(self):
      return f"{self.patient.full_name} - {self.doctor.full_name} - {self.appointment_date}"

    def clean(self):
        appointment_time = self.appointment_date.time()
        if appointment_time < self.doctor.available_from or appointment_time > self.doctor.available_to:
            raise ValidationError("الموعد خارج ساعات دوام الطبيب")

        overlapping = Appointment.objects.filter(
            doctor=self.doctor,
            appointment_date=self.appointment_date
        )
        
        if self.pk:
            overlapping = overlapping.exclude(pk=self.pk)

        if overlapping.exists():
            raise ValidationError("الطبيب لديه موعد آخر بنفس الوقت")

    def save(self, *args, **kwargs):
        
        self.full_clean()
        super().save(*args, **kwargs)

class Prescription(models.Model):
    appointment = models.OneToOneField(
        "Appointment", 
        on_delete=models.CASCADE, 
        related_name="prescription"
    )
    medications = models.TextField(help_text="قائمة الأدوية وتعليمات الاستخدام")
    doctor_notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prescription for {self.appointment.patient.full_name} - {self.appointment.doctor.full_name}"

    def clean(self):
       
        if self.appointment.status != "completed":
            raise ValidationError("لا يمكن إنشاء وصفة إلا إذا كان الموعد مكتملًا.")

    def save(self, *args, **kwargs):
        
        self.full_clean()
        super().save(*args, **kwargs)