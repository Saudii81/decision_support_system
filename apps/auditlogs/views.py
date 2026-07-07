from django.views.generic import ListView
from django.db.models import Q
from .models import AuditLog
from apps.accounts.views import AdminRequiredMixin


class AuditLogListView(AdminRequiredMixin, ListView):
    model = AuditLog
    template_name = 'auditlogs/auditlog_list.html'
    context_object_name = 'logs'
    paginate_by = 50

    def get_queryset(self):
        qs = AuditLog.objects.select_related('user').all()
        action = self.request.GET.get('action')
        q = self.request.GET.get('q')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        if action:
            qs = qs.filter(action=action)
        if q:
            qs = qs.filter(
                models.Q(user__email__icontains=q) |
                models.Q(description__icontains=q) |
                models.Q(model_name__icontains=q)
            )
        if date_from:
            qs = qs.filter(timestamp__gte=date_from)
        if date_to:
            qs = qs.filter(timestamp__lte=date_to)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['action_choices'] = AuditLog.ACTION_CHOICES
        return ctx
