from django.urls import path
from . import views

app_name = 'production'

urlpatterns = [
    path('', views.ProductionRecordListView.as_view(), name='list'),
    path('create/', views.ProductionRecordCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ProductionRecordDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.ProductionRecordUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.ProductionRecordDeleteView.as_view(), name='delete'),
]
