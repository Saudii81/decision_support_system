from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'inventory', api_views.InventoryRecordViewSet, basename='api-inventory')

urlpatterns = router.urls
