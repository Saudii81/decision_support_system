import pytest
from datetime import date
from django.urls import reverse
from rest_framework.test import APIClient
from model_bakery import baker
from .models import ProductionRecord
from apps.accounts.models import User
from apps.departments.models import Department


@pytest.mark.django_db
class TestProductionRecordModel:
    def test_create_record(self):
        dept = baker.make(Department)
        user = baker.make(User)
        record = ProductionRecord.objects.create(
            product_name='Test Product',
            production_date=date.today(),
            planned_quantity=100,
            actual_quantity=90,
            production_cost=5000,
            department=dept,
            created_by=user,
        )
        assert record.efficiency == 90.0
        assert record.variance == -10
        assert record.cost_per_unit == 55.56

    def test_efficiency_zero_planned(self):
        dept = baker.make(Department)
        record = baker.make(ProductionRecord, planned_quantity=0, department=dept)
        assert record.efficiency == 0


@pytest.mark.django_db
class TestProductionViews:
    @pytest.fixture
    def manager_client(self):
        user = baker.make(User, role=User.Role.MANAGER)
        client = APIClient()
        client.force_login(user)
        return client

    def test_production_list(self, manager_client):
        dept = baker.make(Department)
        baker.make(ProductionRecord, department=dept, _quantity=5)
        url = reverse('production:list')
        response = manager_client.get(url)
        assert response.status_code == 200

    def test_production_create(self, manager_client):
        dept = baker.make(Department)
        url = reverse('production:create')
        data = {
            'product_name': 'New Product',
            'production_date': date.today().isoformat(),
            'planned_quantity': 100,
            'actual_quantity': 95,
            'production_cost': 4500,
            'department': dept.id,
        }
        response = manager_client.post(url, data)
        assert response.status_code == 302
        assert ProductionRecord.objects.filter(product_name='New Product').exists()


@pytest.mark.django_db
class TestProductionAPI:
    def test_list_production(self):
        dept = baker.make(Department)
        baker.make(ProductionRecord, department=dept, _quantity=3)
        client = APIClient()
        user = baker.make(User, role=User.Role.MANAGER)
        client.force_authenticate(user=user)
        response = client.get('/api/production/')
        assert response.status_code == 200
        assert len(response.data['results']) == 3
