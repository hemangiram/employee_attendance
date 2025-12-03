from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from .models import Attendance
from .serializers import AttendanceSerializer
from django.utils import timezone



class PunchInView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        Attendance.objects.create(user = request.user)
        return Response({"message":"punch_in sucessfully"})


class PunchOutView(APIView):
    permission_classes = [IsAuthenticated]


    def post(self, request):
        attendance = Attendance.objects.filter(user = request.user, punch_out = None).last()
        if attendance is None:
            return Response({"error":"no active punch_in"}, status=400)
        attendance.punch_out = timezone.now()
        attendance.save()
        return Response({"message":"punch_out sucessfully"})
    


class AttendanceReport(APIView):
    permission_classes = [IsAuthenticated]


    def get(self,request):
        record = Attendance.objects.filter(user = request.user)
        return Response(AttendanceSerializer(record, many = True).data)