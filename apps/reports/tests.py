import pytest
from datetime import date
from django.urls import reverse
from django.utils import timezone
from model_bakery import baker
from apps.accounts.models import User
from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.departments.models import Department


@pytest.mark.django_db
class TestReports:
    @pytest.fixture
    def manager_client(self):
        user = baker.make(User, role=User.Role.MANAGER)
        client = type('Client', (), {})()
        client.user = user
        from django.test import Client
        client = Client()
        client.force_login(user)
        return client

    def test_report_index(self, client):
        user = baker.make(User, role=User.Role.MANAGER)
        client.force_login(user)
        url = reverse('reports:index')
        response = client.get(url)
        assert response.status_code == 200

    def test_production_report(self, client):
        user = baker.make(User, role=User.Role.MANAGER)
        client.force_login(user)
        url = reverse('reports:production')
        response = client.get(url)
        assert response.status_code == 200

    def test_inventory_report(self, client):
        user = baker.make(User, role=User.Role.MANAGER)
        client.force_login(user)
        url = reverse('reports:inventory')
        response = client.get(url)
        assert response.status_code == 200

    def test_export_csv(self, client):
        user = baker.make(User, role=User.Role.MANAGER)
        dept = baker.make(Department)
        baker.make(ProductionRecord, department=dept, _quantity=5)
        client.force_login(user)
        url = reverse('reports:export') + '?type=production&format=csv'
        response = client.get(url)
        assert response.status_code == 200
        assert response['Content-Type'] == 'text/csv'
