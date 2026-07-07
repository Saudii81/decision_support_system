from django.db import models
from django.utils.translation import gettext_lazy as _


class InventoryRecord(models.Model):
    CATEGORY_CHOICES = [
        ('RAW_MATERIAL', _('Raw Material')),
        ('WORK_IN_PROGRESS', _('Work in Progress')),
        ('FINISHED_GOODS', _('Finished Goods')),
        ('SUPPLIES', _('Supplies')),
        ('SPARE_PARTS', _('Spare Parts')),
    ]

    item_name = models.CharField(_('item name'), max_length=200)
    category = models.CharField(_('category'), max_length=50, choices=CATEGORY_CHOICES, default='RAW_MATERIAL')
    quantity_in_stock = models.PositiveIntegerField(_('quantity in stock'), default=0)
    reorder_level = models.PositiveIntegerField(_('reorder level'), default=10)
    unit_cost = models.DecimalField(_('unit cost'), max_digits=10, decimal_places=2, default=0)
    last_updated = models.DateTimeField(_('last updated'), auto_now=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)

    class Meta:
        verbose_name = _('inventory record')
        verbose_name_plural = _('inventory records')
        ordering = ['item_name']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['quantity_in_stock']),
        ]

    def __str__(self):
        return f'{self.item_name} ({self.quantity_in_stock} units)'

    @property
    def stock_status(self):
        if self.quantity_in_stock <= 0:
            return 'CRITICAL'
        elif self.quantity_in_stock <= self.reorder_level:
            return 'LOW'
        return 'HEALTHY'

    @property
    def stock_value(self):
        return round(self.quantity_in_stock * self.unit_cost, 2)

    @property
    def needs_reorder(self):
        return self.quantity_in_stock <= self.reorder_level
