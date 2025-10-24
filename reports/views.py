from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse
from attendance.models import Attendance
from payroll.models import Payslip
from leave.models import Leave
from employees.models import Employee
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO
import csv



@api_view(['GET'])
def generate_report(request):
    total_employees = Employee.objects.count()
    total_attendance = Attendance.objects.count()
    total_payslips = Payslip.objects.count()
    total_leaves = Leave.objects.count()

    report = {
        "total_employees": total_employees,
        "total_attendance_records": total_attendance,
        "total_payslips": total_payslips,
        "total_leaves": total_leaves,
    }
    return Response(report)



@api_view(['GET'])
def export_report_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="hr_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Metric', 'Count'])
    writer.writerow(['Total Employees', Employee.objects.count()])
    writer.writerow(['Attendance Records', Attendance.objects.count()])
    writer.writerow(['Payslips', Payslip.objects.count()])
    writer.writerow(['Leave Applications', Leave.objects.count()])

    return response



@api_view(['GET'])
def export_report_pdf(request):
    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)

    # Title
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, 750, "HR Management System Summary Report")

    # Content
    p.setFont("Helvetica", 12)
    y = 700
    p.drawString(100, y, f"Total Employees: {Employee.objects.count()}")
    p.drawString(100, y - 20, f"Total Attendance Records: {Attendance.objects.count()}")
    p.drawString(100, y - 40, f"Total Payslips: {Payslip.objects.count()}")
    p.drawString(100, y - 60, f"Total Leave Applications: {Leave.objects.count()}")

    # Finish
    p.showPage()
    p.save()

    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename=\"hr_report.pdf\"'
    return response
