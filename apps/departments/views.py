from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from .models import Department
from apps.accounts.views import AdminRequiredMixin


class DepartmentListView(AdminRequiredMixin, ListView):
    model = Department
    template_name = 'departments/department_list.html'
    context_object_name = 'departments'
    paginate_by = 20

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q')
        if q:
            qs = qs.filter(name__icontains=q)
        return qs


class DepartmentCreateView(AdminRequiredMixin, SuccessMessageMixin, CreateView):
    model = Department
    template_name = 'departments/department_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('departments:list')
    success_message = 'Department created successfully.'


class DepartmentUpdateView(AdminRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Department
    template_name = 'departments/department_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('departments:list')
    success_message = 'Department updated successfully.'


class DepartmentDetailView(AdminRequiredMixin, DetailView):
    model = Department
    template_name = 'departments/department_detail.html'
    context_object_name = 'department'


class DepartmentDeleteView(AdminRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Department
    template_name = 'departments/department_confirm_delete.html'
    success_url = reverse_lazy('departments:list')
    success_message = 'Department deleted successfully.'
