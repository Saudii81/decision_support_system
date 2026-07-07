from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'audit-logs', api_views.AuditLogViewSet, basename='api-auditlog')

urlpatterns = router.urls
