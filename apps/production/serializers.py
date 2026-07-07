from rest_framework import serializers
from .models import ProductionRecord


class ProductionRecordSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(source='department.name', read_only=True)
    created_by_name = serializers.SerializerMethodField()
    efficiency = serializers.FloatField(read_only=True)
    cost_per_unit = serializers.FloatField(read_only=True)

    class Meta:
        model = ProductionRecord
        fields = [
            'id', 'product_name', 'production_date', 'planned_quantity',
            'actual_quantity', 'production_cost', 'department', 'department_name',
            'created_by', 'created_by_name', 'notes', 'efficiency',
            'cost_per_unit', 'variance', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at', 'efficiency']

    def get_created_by_name(self, obj):
        if obj.created_by:
            return obj.created_by.get_full_name() or obj.created_by.email
        return ''
