from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Payslip
from .serializers import PayslipSerializer
from employees.models import Employee


# Custom permission for Admin employees only
class IsAdminEmployee(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        try:
            employee = Employee.objects.get(user=request.user)
            return employee.role == 'Admin'
        except Employee.DoesNotExist:
            return False


class PayslipViewSet(viewsets.ModelViewSet):
    queryset = Payslip.objects.all()
    serializer_class = PayslipSerializer
    permission_classes = [permissions.IsAuthenticated]

    # ✅ Only Admin can generate payslip
    @action(detail=False, methods=['post'], permission_classes=[IsAdminEmployee])
    def generate(self, request):
        employee_id = request.data.get('employee_id')
        month = request.data.get('month')
        gross_salary = request.data.get('gross_salary')
        deductions = request.data.get('deductions', 0)

        if not employee_id or not month or not gross_salary:
            return Response(
                {'error': 'Employee ID, month, and gross salary are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            employee = Employee.objects.get(id=employee_id)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found.'}, status=status.HTTP_404_NOT_FOUND)

        net_salary = float(gross_salary) - float(deductions)

        payslip = Payslip.objects.create(
            employee=employee,
            month=month,
            gross_salary=gross_salary,
            deductions=deductions,
            net_salary=net_salary
        )

        serializer = PayslipSerializer(payslip)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # ✅ Employees can view their own payslip history
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def history(self, request):
        try:
            employee = Employee.objects.get(user=request.user)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found.'}, status=status.HTTP_404_NOT_FOUND)

        payslips = Payslip.objects.filter(employee=employee).order_by('-month')
        serializer = PayslipSerializer(payslips, many=True)
        return Response(serializer.data)

