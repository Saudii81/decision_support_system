from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.contrib import messages
from django.db.models import Q
from .models import ProductionRecord
from .forms import ProductionRecordForm, ProductionFilterForm
from apps.accounts.views import ManagerRequiredMixin, AdminRequiredMixin


class ProductionRecordListView(ManagerRequiredMixin, ListView):
    model = ProductionRecord
    template_name = 'production/production_list.html'
    context_object_name = 'records'
    paginate_by = 25

    def get_queryset(self):
        qs = ProductionRecord.objects.select_related('department', 'created_by').all()
        if self.request.user.role == 'STAFF':
            qs = qs.filter(created_by=self.request.user)
        q = self.request.GET.get('q')
        dept = self.request.GET.get('department')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')
        if q:
            qs = qs.filter(
                Q(product_name__icontains=q) |
                Q(department__name__icontains=q)
            )
        if dept:
            qs = qs.filter(department_id=dept)
        if date_from:
            qs = qs.filter(production_date__gte=date_from)
        if date_to:
            qs = qs.filter(production_date__lte=date_to)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter_form'] = ProductionFilterForm(self.request.GET)
        return ctx


class ProductionRecordCreateView(ManagerRequiredMixin, SuccessMessageMixin, CreateView):
    model = ProductionRecord
    form_class = ProductionRecordForm
    template_name = 'production/production_form.html'
    success_url = reverse_lazy('production:list')
    success_message = 'Production record created successfully.'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductionRecordUpdateView(ManagerRequiredMixin, SuccessMessageMixin, UpdateView):
    model = ProductionRecord
    form_class = ProductionRecordForm
    template_name = 'production/production_form.html'
    success_url = reverse_lazy('production:list')
    success_message = 'Production record updated successfully.'

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs


class ProductionRecordDetailView(ManagerRequiredMixin, DetailView):
    model = ProductionRecord
    template_name = 'production/production_detail.html'
    context_object_name = 'record'


class ProductionRecordDeleteView(AdminRequiredMixin, SuccessMessageMixin, DeleteView):
    model = ProductionRecord
    template_name = 'production/production_confirm_delete.html'
    success_url = reverse_lazy('production:list')
    success_message = 'Production record deleted successfully.'
