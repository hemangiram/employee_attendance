from rest_framework import serializers
from .models import Attendance

class AttendanceSerializer(serializers.ModelSerializer):
    total_hours = serializers.SerializerMethodField()

    class Meta:
        model = Attendance
        fields = ['id', 'punch_in', 'punch_out', 'total_hours']
    
    def get_total_hours(self,obj):
        return obj.total_hours()
    