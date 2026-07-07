import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from model_bakery import baker
from .models import Department
from apps.accounts.models import User


@pytest.mark.django_db
class TestDepartmentModel:
    def test_create_department(self):
        dept = Department.objects.create(name='Test Dept', description='Test description')
        assert dept.name == 'Test Dept'
        assert str(dept) == 'Test Dept'

    def test_department_ordering(self):
        Department.objects.create(name='Z Dept')
        Department.objects.create(name='A Dept')
        depts = Department.objects.all()
        assert depts[0].name == 'A Dept'


@pytest.mark.django_db
class TestDepartmentViews:
    @pytest.fixture
    def admin_client(self):
        admin = baker.make(User, role=User.Role.ADMIN, is_staff=True, is_superuser=True)
        client = APIClient()
        client.force_login(admin)
        return client

    def test_department_list(self, admin_client):
        baker.make(Department, _quantity=3)
        url = reverse('departments:list')
        response = admin_client.get(url)
        assert response.status_code == 200
        assert 'departments' in response.context

    def test_department_create(self, admin_client):
        url = reverse('departments:create')
        response = admin_client.post(url, {'name': 'New Dept', 'description': 'Desc'})
        assert response.status_code == 302
        assert Department.objects.filter(name='New Dept').exists()


@pytest.mark.django_db
class TestDepartmentAPI:
    def test_list_departments(self):
        baker.make(Department, _quantity=3)
        client = APIClient()
        user = baker.make(User)
        client.force_authenticate(user=user)
        url = '/api/departments/'
        response = client.get(url)
        assert response.status_code == 200
        assert len(response.data['results']) == 3
