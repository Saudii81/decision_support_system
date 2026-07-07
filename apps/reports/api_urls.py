from django.urls import path
from . import api_views

urlpatterns = [
    path('reports/export/', api_views.ReportExportAPIView.as_view(), name='api-report-export'),
]
