from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('', views.AnalyticsDashboardView.as_view(), name='dashboard'),
    path('efficiency/', views.EfficiencyView.as_view(), name='efficiency'),
    path('cost/', views.CostAnalysisView.as_view(), name='cost'),
    path('inventory/', views.InventoryAnalyticsView.as_view(), name='inventory'),
    path('trends/', views.TrendView.as_view(), name='trends'),
    path('kpi/', views.KPIView.as_view(), name='kpi'),
]
