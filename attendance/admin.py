from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('employee', 'check_in', 'check_out', 'status')
    list_filter = ('status', 'check_in')
    search_fields = ('employee__user__username',)
