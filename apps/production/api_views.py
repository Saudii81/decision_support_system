from rest_framework import viewsets, permissions
from .models import ProductionRecord
from .serializers import ProductionRecordSerializer
from apps.accounts.permissions import IsAdmin, IsManager, CanManageProduction


class ProductionRecordViewSet(viewsets.ModelViewSet):
    queryset = ProductionRecord.objects.select_related('department', 'created_by').all()
    serializer_class = ProductionRecordSerializer
    filterset_fields = ['department', 'created_by', 'production_date']
    search_fields = ['product_name', 'department__name']
    ordering_fields = ['production_date', 'planned_quantity', 'actual_quantity', 'production_cost']

    def get_permissions(self):
        if self.action in ['destroy']:
            self.permission_classes = [IsAdmin]
        elif self.action in ['update', 'partial_update']:
            self.permission_classes = [IsAdmin | IsManager]
        else:
            self.permission_classes = [permissions.IsAuthenticated]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.user.role == 'STAFF':
            qs = qs.filter(created_by=self.request.user)
        return qs
