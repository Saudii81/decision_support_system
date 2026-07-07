from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('', views.ReportIndexView.as_view(), name='index'),
    path('production/', views.ProductionReportView.as_view(), name='production'),
    path('inventory/', views.InventoryReportView.as_view(), name='inventory'),
    path('departments/', views.DepartmentReportView.as_view(), name='departments'),
    path('cost/', views.CostReportView.as_view(), name='cost'),
    path('kpi/', views.KPIReportView.as_view(), name='kpi'),
    path('export/', views.ExportReportView.as_view(), name='export'),
]
