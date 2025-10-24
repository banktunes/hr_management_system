from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Leave
from .serializers import LeaveSerializer
from employees.models import Employee

class LeaveViewSet(viewsets.ModelViewSet):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer

    # Custom endpoint: /api/leave/apply/
    @action(detail=False, methods=['post'])
    def apply(self, request):
        user = request.user
        if not user.is_authenticated:
            return Response({'error': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            employee = Employee.objects.get(user=user)
        except Employee.DoesNotExist:
            return Response({'error': 'Employee not found'}, status=status.HTTP_404_NOT_FOUND)

        data = request.data
        leave = Leave.objects.create(
            employee=employee,
            start_date=data.get('start_date'),
            end_date=data.get('end_date'),
            reason=data.get('reason'),
        )
        serializer = LeaveSerializer(leave)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # Custom endpoint: /api/leave/{id}/approve/
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        leave = self.get_object()
        leave.status = 'Approved'
        leave.save()
        return Response({'message': 'Leave approved successfully'})

    # Custom endpoint: /api/leave/{id}/reject/
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        leave = self.get_object()
        leave.status = 'Rejected'
        leave.save()
        return Response({'message': 'Leave rejected successfully'})
