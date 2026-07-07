import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from model_bakery import baker
from .models import InventoryRecord
from apps.accounts.models import User


@pytest.mark.django_db
class TestInventoryRecordModel:
    def test_create_inventory(self):
        item = InventoryRecord.objects.create(
            item_name='Test Item',
            category='RAW_MATERIAL',
            quantity_in_stock=50,
            reorder_level=20,
            unit_cost=10.50,
        )
        assert item.stock_status == 'HEALTHY'
        assert item.stock_value == 525.0
        assert not item.needs_reorder

    def test_low_stock(self):
        item = baker.make(InventoryRecord, quantity_in_stock=5, reorder_level=10)
        assert item.stock_status == 'LOW'
        assert item.needs_reorder

    def test_critical_stock(self):
        item = baker.make(InventoryRecord, quantity_in_stock=0, reorder_level=10)
        assert item.stock_status == 'CRITICAL'
        assert item.needs_reorder


@pytest.mark.django_db
class TestInventoryViews:
    @pytest.fixture
    def manager_client(self):
        user = baker.make(User, role=User.Role.MANAGER)
        client = APIClient()
        client.force_login(user)
        return client

    def test_inventory_list(self, manager_client):
        baker.make(InventoryRecord, _quantity=5)
        url = reverse('inventory:list')
        response = manager_client.get(url)
        assert response.status_code == 200

    def test_inventory_create(self, manager_client):
        url = reverse('inventory:create')
        data = {
            'item_name': 'New Item',
            'category': 'RAW_MATERIAL',
            'quantity_in_stock': 100,
            'reorder_level': 20,
            'unit_cost': 15.50,
        }
        response = manager_client.post(url, data)
        assert response.status_code == 302
        assert InventoryRecord.objects.filter(item_name='New Item').exists()


@pytest.mark.django_db
class TestInventoryAPI:
    def test_list_inventory(self):
        baker.make(InventoryRecord, _quantity=3)
        client = APIClient()
        user = baker.make(User)
        client.force_authenticate(user=user)
        response = client.get('/api/inventory/')
        assert response.status_code == 200
        assert len(response.data['results']) == 3
