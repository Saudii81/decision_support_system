from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'production', api_views.ProductionRecordViewSet, basename='api-production')

urlpatterns = router.urls
