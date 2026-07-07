from rest_framework import viewsets, permissions
from django.db.models import F
from .models import InventoryRecord
from .serializers import InventoryRecordSerializer
from apps.accounts.permissions import IsAdmin, CanManageInventory


class InventoryRecordViewSet(viewsets.ModelViewSet):
    queryset = InventoryRecord.objects.all()
    serializer_class = InventoryRecordSerializer
    filterset_fields = ['category']
    search_fields = ['item_name']
    ordering_fields = ['item_name', 'quantity_in_stock', 'unit_cost', 'last_updated']

    def get_permissions(self):
        if self.action in ['destroy']:
            self.permission_classes = [IsAdmin]
        else:
            self.permission_classes = [permissions.IsAuthenticated]
        return super().get_permissions()
