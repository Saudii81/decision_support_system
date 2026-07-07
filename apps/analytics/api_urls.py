from django.urls import path
from . import api_views

urlpatterns = [
    path('analytics/', api_views.AnalyticsAPIView.as_view(), name='api-analytics'),
]
