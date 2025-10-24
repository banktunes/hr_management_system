from rest_framework import permissions 
from employees.models import Employee 

class IsAdminEmployee(permissions.BasePermission):
    """
    Allow only Admin role employees to generate payroll
    """
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        try:
            employee = Employee.objects.get(user=request.user)
            return employee.role == 'Admin'
        except Employee.DoesNotExit:
            return False 