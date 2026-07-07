from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import TemplateView, View
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db.models import Sum, Count, F, Q
from django.contrib import messages
from django.utils import timezone

from apps.accounts.views import ManagerRequiredMixin
from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.departments.models import Department
from apps.analytics.engine import AnalyticsEngine
from .utils import ReportExporter


class ReportIndexView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/report_index.html'


class ProductionReportView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/production_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        dept = self.request.GET.get('department')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')

        qs = ProductionRecord.objects.select_related('department', 'created_by').all()
        if dept:
            qs = qs.filter(department_id=dept)
        if date_from:
            qs = qs.filter(production_date__gte=date_from)
        if date_to:
            qs = qs.filter(production_date__lte=date_to)

        ctx['records'] = qs.order_by('-production_date')[:100]
        ctx['departments'] = Department.objects.all()
        return ctx


class InventoryReportView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/inventory_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        cat = self.request.GET.get('category')
        status = self.request.GET.get('status')

        qs = InventoryRecord.objects.all()
        if cat:
            qs = qs.filter(category=cat)
        if status == 'low':
            qs = qs.filter(quantity_in_stock__lte=F('reorder_level'))
        elif status == 'critical':
            qs = qs.filter(quantity_in_stock=0)
        elif status == 'healthy':
            qs = qs.filter(quantity_in_stock__gt=F('reorder_level'))

        ctx['records'] = qs.order_by('item_name')
        ctx['categories'] = InventoryRecord.CATEGORY_CHOICES
        return ctx


class DepartmentReportView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/department_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['departments'] = engine.department_performance()
        return ctx


class CostReportView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/cost_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['cost_data'] = engine.cost_analysis()
        ctx['department_performance'] = engine.department_performance()
        return ctx


class KPIReportView(ManagerRequiredMixin, TemplateView):
    template_name = 'reports/kpi_report.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        engine = AnalyticsEngine()
        ctx['kpi'] = engine.kpi_summary()
        ctx['monthly_trend'] = engine.monthly_production_trend()
        ctx['inventory_status'] = engine.inventory_status()
        ctx['department_performance'] = engine.department_performance()
        return ctx


class ExportReportView(ManagerRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        report_type = request.GET.get('type', 'production')
        export_format = request.GET.get('format', 'csv')

        if report_type == 'production':
            return self._export_production(request, export_format)
        elif report_type == 'inventory':
            return self._export_inventory(request, export_format)
        elif report_type == 'department':
            return self._export_department(request, export_format)
        elif report_type == 'cost':
            return self._export_cost(request, export_format)
        elif report_type == 'kpi':
            return self._export_kpi(request, export_format)
        else:
            messages.error(request, 'Invalid report type.')
            return self._redirect_back(request)

    def _export_production(self, request, fmt):
        qs = ProductionRecord.objects.select_related('department').all()[:1000]
        headers = ['Product Name', 'Date', 'Department', 'Planned', 'Actual', 'Efficiency %', 'Cost']
        data = []
        for r in qs:
            data.append([r.product_name, r.production_date, r.department.name,
                         r.planned_quantity, r.actual_quantity, r.efficiency, float(r.production_cost)])

        fn = f'production_report_{timezone.now().strftime("%Y%m%d")}'
        if fmt == 'csv':
            return ReportExporter.export_csv(headers, data, fn)
        elif fmt == 'excel':
            return ReportExporter.export_excel(headers, data, fn, 'Production')
        elif fmt == 'pdf':
            return ReportExporter.export_pdf('Production Report', headers, data, fn)
        return self._redirect_back(request)

    def _export_inventory(self, request, fmt):
        qs = InventoryRecord.objects.all()
        headers = ['Item Name', 'Category', 'Qty In Stock', 'Reorder Level', 'Status', 'Unit Cost', 'Total Value']
        data = []
        for r in qs:
            data.append([r.item_name, r.get_category_display(), r.quantity_in_stock,
                         r.reorder_level, r.stock_status, float(r.unit_cost), r.stock_value])

        fn = f'inventory_report_{timezone.now().strftime("%Y%m%d")}'
        if fmt == 'csv':
            return ReportExporter.export_csv(headers, data, fn)
        elif fmt == 'excel':
            return ReportExporter.export_excel(headers, data, fn, 'Inventory')
        elif fmt == 'pdf':
            return ReportExporter.export_pdf('Inventory Report', headers, data, fn)
        return self._redirect_back(request)

    def _export_department(self, request, fmt):
        engine = AnalyticsEngine()
        dept_data = engine.department_performance()
        headers = ['Department', 'Records', 'Total Planned', 'Total Actual', 'Efficiency %', 'Total Cost']
        data = [[d['name'], d['record_count'], d['planned'], d['actual'],
                 d['efficiency'], d['cost']] for d in dept_data]

        fn = f'department_report_{timezone.now().strftime("%Y%m%d")}'
        if fmt == 'csv':
            return ReportExporter.export_csv(headers, data, fn)
        elif fmt == 'excel':
            return ReportExporter.export_excel(headers, data, fn, 'Departments')
        elif fmt == 'pdf':
            return ReportExporter.export_pdf('Department Report', headers, data, fn)
        return self._redirect_back(request)

    def _export_cost(self, request, fmt):
        engine = AnalyticsEngine()
        cost_data = engine.cost_analysis()
        headers = ['Month', 'Total Cost', 'Total Units', 'Cost Per Unit', 'Records']
        data = [[c['month'], c['total_cost'], c['total_units'], c['cost_per_unit'], c['count']] for c in cost_data]

        fn = f'cost_report_{timezone.now().strftime("%Y%m%d")}'
        if fmt == 'csv':
            return ReportExporter.export_csv(headers, data, fn)
        elif fmt == 'excel':
            return ReportExporter.export_excel(headers, data, fn, 'Cost')
        elif fmt == 'pdf':
            return ReportExporter.export_pdf('Cost Report', headers, data, fn)
        return self._redirect_back(request)

    def _export_kpi(self, request, fmt):
        engine = AnalyticsEngine()
        kpi = engine.kpi_summary()
        headers = ['KPI', 'Value']
        data = [[k, v] for k, v in kpi.items()]
        fn = f'kpi_report_{timezone.now().strftime("%Y%m%d")}'
        if fmt == 'csv':
            return ReportExporter.export_csv(headers, data, fn)
        elif fmt == 'excel':
            return ReportExporter.export_excel(headers, data, fn, 'KPI')
        elif fmt == 'pdf':
            return ReportExporter.export_pdf('KPI Report', headers, data, fn)
        return self._redirect_back(request)

    def _redirect_back(self, request):
        ref = request.META.get('HTTP_REFERER', reverse_lazy('reports:index'))
        return redirect(ref)
