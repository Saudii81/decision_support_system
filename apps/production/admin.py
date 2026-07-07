from django.contrib import admin
from .models import ProductionRecord


@admin.register(ProductionRecord)
class ProductionRecordAdmin(admin.ModelAdmin):
    list_display = ['product_name', 'production_date', 'department', 'planned_quantity', 'actual_quantity', 'efficiency', 'production_cost', 'created_by']
    list_filter = ['department', 'production_date']
    search_fields = ['product_name', 'department__name']
    date_hierarchy = 'production_date'
