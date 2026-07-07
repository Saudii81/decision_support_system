import pytest
from datetime import date, timedelta
from django.utils import timezone
from model_bakery import baker
from apps.production.models import ProductionRecord
from apps.inventory.models import InventoryRecord
from apps.departments.models import Department
from apps.accounts.models import User
from .engine import AnalyticsEngine


@pytest.mark.django_db
class TestAnalyticsEngine:
    @pytest.fixture
    def setup_data(self):
        dept = baker.make(Department, name='Test Dept')
        user = baker.make(User)
        for i in range(30):
            day = date.today() - timedelta(days=i)
            baker.make(
                ProductionRecord,
                department=dept,
                production_date=day,
                planned_quantity=100,
                actual_quantity=90,
                production_cost=5000,
                created_by=user,
            )
        baker.make(InventoryRecord, quantity_in_stock=100, reorder_level=20, _quantity=10)
        baker.make(InventoryRecord, quantity_in_stock=5, reorder_level=20, _quantity=3)
        baker.make(InventoryRecord, quantity_in_stock=0, reorder_level=10, _quantity=2)
        return dept

    def test_production_efficiency(self, setup_data):
        engine = AnalyticsEngine()
        result = engine.production_efficiency()
        assert result['efficiency'] == 90.0
        assert result['count'] == 30

    def test_monthly_production_trend(self, setup_data):
        engine = AnalyticsEngine()
        trend = engine.monthly_production_trend()
        assert len(trend) > 0
        assert 'month' in trend[0]

    def test_department_performance(self, setup_data):
        engine = AnalyticsEngine()
        result = engine.department_performance()
        assert len(result) > 0
        assert result[0]['efficiency'] == 90.0

    def test_inventory_status(self, setup_data):
        engine = AnalyticsEngine()
        result = engine.inventory_status()
        assert result['total'] == 15
        assert result['healthy'] == 10
        assert result['low'] == 3
        assert result['critical'] == 2

    def test_inventory_by_category(self, setup_data):
        engine = AnalyticsEngine()
        result = engine.inventory_by_category()
        assert len(result) > 0

    def test_cost_analysis(self, setup_data):
        engine = AnalyticsEngine()
        result = engine.cost_analysis()
        assert len(result) > 0

    def test_kpi_summary(self, setup_data):
        engine = AnalyticsEngine()
        kpi = engine.kpi_summary()
        assert 'total_products_produced' in kpi
        assert 'total_inventory_items' in kpi
        assert 'production_efficiency' in kpi
