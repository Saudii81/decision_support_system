from django.urls import path
from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'users', api_views.UserViewSet, basename='api-user')

urlpatterns = [
    path('auth/login/', api_views.LoginAPIView.as_view(), name='api-login'),
    path('auth/logout/', api_views.LogoutAPIView.as_view(), name='api-logout'),
    path('auth/me/', api_views.CurrentUserAPIView.as_view(), name='api-me'),
    path('auth/change-password/', api_views.ChangePasswordAPIView.as_view(), name='api-change-password'),
] + router.urls
