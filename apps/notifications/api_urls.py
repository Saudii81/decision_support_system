from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'notifications', api_views.NotificationViewSet, basename='api-notification')

urlpatterns = router.urls
