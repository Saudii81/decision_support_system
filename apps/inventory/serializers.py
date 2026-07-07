from rest_framework import serializers
from .models import InventoryRecord


class InventoryRecordSerializer(serializers.ModelSerializer):
    stock_status = serializers.CharField(read_only=True)
    stock_value = serializers.FloatField(read_only=True)

    class Meta:
        model = InventoryRecord
        fields = [
            'id', 'item_name', 'category', 'quantity_in_stock', 'reorder_level',
            'unit_cost', 'stock_status', 'stock_value', 'needs_reorder', 'last_updated', 'created_at'
        ]
        read_only_fields = ['id', 'last_updated', 'created_at']
