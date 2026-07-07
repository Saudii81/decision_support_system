from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.http import JsonResponse
from .engine import AnalyticsEngine
from apps.accounts.views import ManagerRequiredMixin


class AnalyticsDashboardView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/analytics_dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['monthly_trend'] = engine.monthly_production_trend()
        ctx['department_performance'] = engine.department_performance()
        ctx['inventory_status'] = engine.inventory_status()
        ctx['inventory_by_category'] = engine.inventory_by_category()
        ctx['cost_data'] = engine.cost_analysis()
        ctx['kpi'] = engine.kpi_summary()
        return ctx


class EfficiencyView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/efficiency.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        dept_id = self.request.GET.get('department')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        ctx['efficiency_data'] = engine.production_efficiency(dept_id, date_from, date_to)
        ctx['department_performance'] = engine.department_performance()
        return ctx


class CostAnalysisView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/cost_analysis.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['cost_data'] = engine.cost_analysis()
        ctx['department_performance'] = engine.department_performance()
        return ctx


class InventoryAnalyticsView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/inventory_analytics.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['inventory_status'] = engine.inventory_status()
        ctx['inventory_by_category'] = engine.inventory_by_category()
        return ctx


class TrendView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/trends.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        dept_id = self.request.GET.get('department')
        ctx['monthly_trend'] = engine.monthly_production_trend(dept_id)
        ctx['weekly_data'] = engine.weekly_production(dept_id)
        return ctx


class KPIView(ManagerRequiredMixin, TemplateView):
    template_name = 'analytics/kpi.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['kpi'] = engine.kpi_summary()
        ctx['monthly_trend'] = engine.monthly_production_trend()
        ctx['inventory_status'] = engine.inventory_status()
        return ctx
