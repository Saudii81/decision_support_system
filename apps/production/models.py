from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import MinValueValidator


class ProductionRecord(models.Model):
    product_name = models.CharField(_('product name'), max_length=200)
    production_date = models.DateField(_('production date'))
    planned_quantity = models.PositiveIntegerField(_('planned quantity'), validators=[MinValueValidator(1)])
    actual_quantity = models.PositiveIntegerField(_('actual quantity'), default=0)
    production_cost = models.DecimalField(_('production cost'), max_digits=12, decimal_places=2, default=0)
    department = models.ForeignKey(
        'departments.Department',
        on_delete=models.CASCADE,
        related_name='production_records',
        verbose_name=_('department'),
    )
    created_by = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        related_name='production_records',
        verbose_name=_('created by'),
    )
    notes = models.TextField(_('notes'), blank=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    class Meta:
        verbose_name = _('production record')
        verbose_name_plural = _('production records')
        ordering = ['-production_date', '-created_at']
        indexes = [
            models.Index(fields=['production_date']),
            models.Index(fields=['department', 'production_date']),
        ]

    def __str__(self):
        return f'{self.product_name} - {self.production_date}'

    @property
    def efficiency(self):
        if self.planned_quantity > 0:
            return round((self.actual_quantity / self.planned_quantity) * 100, 2)
        return 0

    @property
    def variance(self):
        return self.actual_quantity - self.planned_quantity

    @property
    def cost_per_unit(self):
        if self.actual_quantity > 0:
            return round(self.production_cost / self.actual_quantity, 2)
        return 0
