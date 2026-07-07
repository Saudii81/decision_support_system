from django.contrib import admin
from .models import InventoryRecord


@admin.register(InventoryRecord)
class InventoryRecordAdmin(admin.ModelAdmin):
    list_display = ['item_name', 'category', 'quantity_in_stock', 'reorder_level', 'stock_status', 'unit_cost', 'stock_value']
    list_filter = ['category', 'quantity_in_stock']
    search_fields = ['item_name']
