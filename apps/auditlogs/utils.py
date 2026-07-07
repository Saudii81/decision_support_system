from .models import AuditLog


def log_audit_action(user, action, model_name, object_id=None, description='', request=None):
    ip_address = None
    if request:
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip_address = x_forwarded_for.split(',')[0]
        else:
            ip_address = request.META.get('REMOTE_ADDR')

    AuditLog.objects.create(
        user=user if user.is_authenticated else None,
        action=action,
        model_name=model_name,
        object_id=object_id,
        description=description,
        ip_address=ip_address,
    )


class AuditLogMixin:
    def dispatch(self, request, *args, **kwargs):
        response = super().dispatch(request, *args, **kwargs)
        if request.user.is_authenticated:
            action_map = {
                'POST': 'CREATE',
                'PUT': 'UPDATE',
                'PATCH': 'UPDATE',
                'DELETE': 'DELETE',
                'GET': 'VIEW',
            }
            action = action_map.get(request.method, 'VIEW')
            model_name = self.__class__.__name__
            log_audit_action(
                user=request.user,
                action=action,
                model_name=model_name,
                description=f'{action} on {model_name}',
                request=request,
            )
        return response
