import pytest
from django.conf import settings


@pytest.fixture(autouse=True)
def enable_db_access_for_all_tests(db):
    pass


@pytest.fixture
def api_client():
    from rest_framework.test import APIClient
    return APIClient()


@pytest.fixture
def admin_user():
    from apps.accounts.models import User
    return User.objects.create_superuser(
        email='admin@test.com',
        username='admin',
        password='admin123'
    )


@pytest.fixture
def manager_user():
    from apps.accounts.models import User
    from apps.departments.models import Department
    dept = Department.objects.create(name='Test Dept')
    return User.objects.create_user(
        email='manager@test.com',
        username='manager',
        password='manager123',
        role='MANAGER',
        department=dept,
    )


@pytest.fixture
def staff_user():
    from apps.accounts.models import User
    from apps.departments.models import Department
    dept = Department.objects.create(name='Staff Dept')
    return User.objects.create_user(
        email='staff@test.com',
        username='staff',
        password='staff123',
        role='STAFF',
        department=dept,
    )


@pytest.fixture
def department():
    from apps.departments.models import Department
    return Department.objects.create(name='Assembly', description='Assembly department')
