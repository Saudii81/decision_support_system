from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.dashboard.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('departments/', include('apps.departments.urls')),
    path('production/', include('apps.production.urls')),
    path('inventory/', include('apps.inventory.urls')),
    path('analytics/', include('apps.analytics.urls')),
    path('reports/', include('apps.reports.urls')),
    path('notifications/', include('apps.notifications.urls')),
    path('auditlogs/', include('apps.auditlogs.urls')),
    path('api/', include('apps.accounts.api_urls')),
    path('api/', include('apps.departments.api_urls')),
    path('api/', include('apps.production.api_urls')),
    path('api/', include('apps.inventory.api_urls')),
    path('api/', include('apps.analytics.api_urls')),
    path('api/', include('apps.reports.api_urls')),
    path('api/', include('apps.notifications.api_urls')),
    path('api/', include('apps.auditlogs.api_urls')),
    path('api-auth/', include('rest_framework.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    import debug_toolbar
    urlpatterns.append(path('__debug__/', include(debug_toolbar.urls)))
