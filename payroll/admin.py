from django.contrib import admin
from .models import Payslip

@admin.register(Payslip)
class PayslipAdmin(admin.ModelAdmin):
    list_display = ('employee', 'month', 'gross_salary', 'deductions', 'net_salary', 'created_at')
    search_fields = ('employee__user__username', 'month')
    list_filter = ('month',)


