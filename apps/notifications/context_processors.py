from .models import Notification


def notification_processor(request):
    if request.user.is_authenticated:
        return {
            'unread_notifications_count': Notification.objects.filter(
                user=request.user, is_read=False
            ).count(),
            'recent_notifications': Notification.objects.filter(
                user=request.user
            )[:5],
        }
    return {}
