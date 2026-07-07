from django import forms
from .models import ProductionRecord


class ProductionRecordForm(forms.ModelForm):
    class Meta:
        model = ProductionRecord
        fields = ['product_name', 'production_date', 'planned_quantity', 'actual_quantity', 'production_cost', 'department', 'notes']
        widgets = {
            'product_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter product name'}),
            'production_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'planned_quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'actual_quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'production_cost': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'department': forms.Select(attrs={'class': 'form-select'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Optional notes'}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if self.user and self.user.role == 'STAFF':
            self.fields['department'].initial = self.user.department
            self.fields['department'].widget.attrs['readonly'] = True


class ProductionFilterForm(forms.Form):
    department = forms.ChoiceField(required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    date_from = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    date_to = forms.DateField(required=False, widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from apps.departments.models import Department
        dept_choices = [('', 'All Departments')] + [(d.id, d.name) for d in Department.objects.all()]
        self.fields['department'].choices = dept_choices
