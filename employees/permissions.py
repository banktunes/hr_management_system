from rest_framework.permissions import BasePermission
from employees.models import Employee


class IsAdminEmployee(BasePermission):
    """
    Allows access only to Admin employees.
    """
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        try:
            employee = Employee.objects.get(user=request.user)
            return employee.role == 'Admin'  # ✅ Only Admins allowed
        except Employee.DoesNotExist:
            return False
