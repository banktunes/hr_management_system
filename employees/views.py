from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    # Custom endpoint: /api/employees/onboard/
    @action(detail=False, methods=['post'])
    def onboard(self, request):
        user_data = request.data.get('user')
        employee_data = request.data.get('employee')

        # ✅ Create user account first
        user = User.objects.create_user(
            username=user_data['username'],
            email=user_data.get('email', ''),
            password=user_data['password']
        )

        # ✅ Create employee profile linked to user
        employee = Employee.objects.create(
            user=user,
            department=employee_data['department'],
            position=employee_data['position'],
            join_date=employee_data['join_date'],
            phone=employee_data.get('phone', ''),
            role=employee_data.get('role', 'Employee')
        )

        # ✅ Generate auth token automatically
        token, _ = Token.objects.get_or_create(user=user)

        serializer = EmployeeSerializer(employee)
        return Response({
            'employee': serializer.data,
            'token': token.key
        }, status=status.HTTP_201_CREATED)
