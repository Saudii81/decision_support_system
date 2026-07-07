from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.InventoryRecordListView.as_view(), name='list'),
    path('create/', views.InventoryRecordCreateView.as_view(), name='create'),
    path('<int:pk>/', views.InventoryRecordDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.InventoryRecordUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.InventoryRecordDeleteView.as_view(), name='delete'),
]
