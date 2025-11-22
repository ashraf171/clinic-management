from rest_framework import serializers
from .models import Patient,Doctor,Appointment,Prescription

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model=Patient
        fields='__all__'
        read_only_fields = ['register_date']
    

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Doctor
        fields='__all__'
        read_only_fields = ['years_of_experience', 'bio']

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Appointment
        fields='__all__'
    def validate(self, data):
        doctor=data['doctor']
        appointment_date=data['appointment_date']
        appointment_time = appointment_date.time()
        if appointment_time < doctor.available_from or appointment_time > doctor.available_to:
            raise serializers.ValidationError("الموعد خارج ساعات دوام الطبيب")
        overlapping = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date
        )
        if self.instance:  
            overlapping = overlapping.exclude(pk=self.instance.pk)

        if overlapping.exists():
            raise serializers.ValidationError("الطبيب لديه موعد آخر بنفس الوقت")

        return data
    
class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = '__all__'

    def validate(self, data):
        appointment = data['appointment']
        if appointment.status != 'completed':
            raise serializers.ValidationError("لا يمكن إنشاء وصفة إلا إذا كان الموعد مكتملًا.")
        return data
