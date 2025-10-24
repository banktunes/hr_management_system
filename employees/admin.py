from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user', 'department', 'position', 'join_date', 'phone')
    search_fields = ('user__username', 'department', 'position')
