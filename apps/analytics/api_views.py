from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from .engine import AnalyticsEngine
from apps.accounts.permissions import CanViewAnalytics


class AnalyticsAPIView(APIView):
    permission_classes = [CanViewAnalytics]

    def get(self, request):
        engine = AnalyticsEngine()
        view_type = request.query_params.get('type', 'kpi')
        dept_id = request.query_params.get('department')

        if view_type == 'efficiency':
            data = engine.production_efficiency(dept_id)
        elif view_type == 'monthly_trend':
            data = engine.monthly_production_trend(dept_id)
        elif view_type == 'department_performance':
            data = engine.department_performance()
        elif view_type == 'inventory_status':
            data = engine.inventory_status()
        elif view_type == 'inventory_category':
            data = engine.inventory_by_category()
        elif view_type == 'cost':
            data = engine.cost_analysis(dept_id)
        elif view_type == 'weekly':
            data = engine.weekly_production(dept_id)
        elif view_type == 'production_vs_plan':
            data = engine.production_vs_plan()
        else:
            data = engine.kpi_summary()

        return Response(data)
