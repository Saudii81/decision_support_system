from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.db.models import Sum, Count, F
from django.shortcuts import render

from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.departments.models import Department
from apps.accounts.models import User
from apps.analytics.engine import AnalyticsEngine
from apps.notifications.models import Notification
from apps.auditlogs.models import AuditLog


class DashboardIndexView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        user = self.request.user

        ctx['user'] = user
        ctx['total_production_records'] = ProductionRecord.objects.count()
        ctx['total_produced'] = ProductionRecord.objects.aggregate(
            total=Sum('actual_quantity')
        )['total'] or 0
        ctx['total_inventory'] = InventoryRecord.objects.count()
        ctx['total_departments'] = Department.objects.count()
        ctx['total_users'] = User.objects.count()

        if user.role in ['ADMIN', 'MANAGER']:
            efficiency = engine.production_efficiency()
            ctx['production_efficiency'] = efficiency['efficiency']
            ctx['inventory_status'] = engine.inventory_status()
            ctx['low_stock_count'] = InventoryRecord.objects.filter(
                quantity_in_stock__lte=F('reorder_level')
            ).count()
            ctx['monthly_trend'] = engine.monthly_production_trend()[-6:]
            ctx['department_performance'] = engine.department_performance()
            ctx['recent_production'] = ProductionRecord.objects.select_related(
                'department', 'created_by'
            ).order_by('-created_at')[:10]
            ctx['recent_inventory'] = InventoryRecord.objects.filter(
                quantity_in_stock__lte=F('reorder_level')
            ).order_by('quantity_in_stock')[:10]
            ctx['notifications'] = Notification.objects.filter(
                user=user, is_read=False
            )[:10]
            ctx['kpi'] = engine.kpi_summary()

        return ctx
