from django.apps import AppConfig


class Meta:
    permissions = [
        ("can_approve_leave", "Can approve leave requests"),
        ("can_process_payroll", "Can process payroll"),
        ("can_view_reports", "Can view reports"),
    ]
