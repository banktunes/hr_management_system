from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Attendance
from .serializers import AttendanceSerializer
from employees.models import Employee

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

    # /api/attendance/clock_in/
    @action(detail=False, methods=['post'])
    def clock_in(self, request):
        user = request.user
        try:
            employee = Employee.objects.get(user=user)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)

        today = timezone.now().date()

        # FIX: check by check_in__date, not date
        already_clocked_in = Attendance.objects.filter(
            employee=employee,
            check_in__date=today
        ).exists()

        if already_clocked_in:
            return Response({'message': 'Already clocked in today'}, status=status.HTTP_400_BAD_REQUEST)

        attendance = Attendance.objects.create(employee=employee, check_in=timezone.now())
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # /api/attendance/clock_out/
    @action(detail=False, methods=['post'])
    def clock_out(self, request):
        user = request.user
        try:
            employee = Employee.objects.get(user=user)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)

        today = timezone.now().date()
        try:
            attendance = Attendance.objects.get(employee=employee, check_in__date=today)
        except Attendance.DoesNotExist:
            return Response({'error': 'No active attendance record found for today'}, status=status.HTTP_400_BAD_REQUEST)

        if attendance.check_out:
            return Response({'message': 'Already clocked out today'}, status=status.HTTP_400_BAD_REQUEST)

        attendance.check_out = timezone.now()
        attendance.save()
        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data, status=status.HTTP_200_OK)
