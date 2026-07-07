from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from django.db.models import Q, F
from .models import InventoryRecord
from .forms import InventoryRecordForm
from apps.accounts.views import ManagerRequiredMixin, AdminRequiredMixin


class InventoryRecordListView(ManagerRequiredMixin, ListView):
    model = InventoryRecord
    template_name = 'inventory/inventory_list.html'
    context_object_name = 'records'
    paginate_by = 25

    def get_queryset(self):
        qs = InventoryRecord.objects.all()
        q = self.request.GET.get('q')
        cat = self.request.GET.get('category')
        status = self.request.GET.get('status')
        if q:
            qs = qs.filter(Q(item_name__icontains=q) | Q(category__icontains=q))
        if cat:
            qs = qs.filter(category=cat)
        if status == 'low':
            qs = qs.filter(quantity_in_stock__lte=F('reorder_level'))
        elif status == 'critical':
            qs = qs.filter(quantity_in_stock=0)
        elif status == 'healthy':
            qs = qs.filter(quantity_in_stock__gt=F('reorder_level'))
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['categories'] = InventoryRecord.CATEGORY_CHOICES
        return ctx


class InventoryRecordCreateView(ManagerRequiredMixin, SuccessMessageMixin, CreateView):
    model = InventoryRecord
    form_class = InventoryRecordForm
    template_name = 'inventory/inventory_form.html'
    success_url = reverse_lazy('inventory:list')
    success_message = 'Inventory record created successfully.'


class InventoryRecordUpdateView(ManagerRequiredMixin, SuccessMessageMixin, UpdateView):
    model = InventoryRecord
    form_class = InventoryRecordForm
    template_name = 'inventory/inventory_form.html'
    success_url = reverse_lazy('inventory:list')
    success_message = 'Inventory record updated successfully.'


class InventoryRecordDetailView(ManagerRequiredMixin, DetailView):
    model = InventoryRecord
    template_name = 'inventory/inventory_detail.html'
    context_object_name = 'record'


class InventoryRecordDeleteView(AdminRequiredMixin, SuccessMessageMixin, DeleteView):
    model = InventoryRecord
    template_name = 'inventory/inventory_confirm_delete.html'
    success_url = reverse_lazy('inventory:list')
    success_message = 'Inventory record deleted successfully.'
