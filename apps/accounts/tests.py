import pytest
from django.urls import reverse
from django.contrib.auth.hashers import check_password
from rest_framework.test import APIClient
from model_bakery import baker
from .models import User


@pytest.mark.django_db
class TestUserModel:
    def test_create_user(self):
        user = User.objects.create_user(
            email='test@test.com',
            username='testuser',
            password='TestPass123'
        )
        assert user.email == 'test@test.com'
        assert user.role == User.Role.STAFF
        assert user.check_password('TestPass123')

    def test_create_admin(self):
        admin = User.objects.create_superuser(
            email='admin@test.com',
            username='admin',
            password='AdminPass123'
        )
        assert admin.is_superuser
        assert admin.is_staff

    def test_role_properties(self):
        admin = baker.make(User, role=User.Role.ADMIN)
        assert admin.is_admin
        assert not admin.is_manager
        assert not admin.is_staff_user

        manager = baker.make(User, role=User.Role.MANAGER)
        assert manager.is_manager
        assert not manager.is_admin

        staff = baker.make(User, role=User.Role.STAFF)
        assert staff.is_staff_user

    def test_has_module_permission(self):
        admin = baker.make(User, role=User.Role.ADMIN)
        assert admin.has_module_permission('users')
        assert admin.has_module_permission('settings')

        manager = baker.make(User, role=User.Role.MANAGER)
        assert manager.has_module_permission('dashboard')
        assert not manager.has_module_permission('users')

        staff = baker.make(User, role=User.Role.STAFF)
        assert staff.has_module_permission('production')
        assert not staff.has_module_permission('analytics')


@pytest.mark.django_db
class TestUserViews:
    @pytest.fixture
    def admin_client(self):
        admin = baker.make(User, role=User.Role.ADMIN, is_staff=True, is_superuser=True)
        client = APIClient()
        client.force_login(admin)
        return client

    @pytest.fixture
    def staff_client(self):
        staff = baker.make(User, role=User.Role.STAFF)
        client = APIClient()
        client.force_login(staff)
        return client

    def test_login_page(self, client):
        url = reverse('accounts:login')
        response = client.get(url)
        assert response.status_code == 200

    def test_user_list_admin_only(self, admin_client, staff_client):
        url = reverse('accounts:user_list')
        response = admin_client.get(url)
        assert response.status_code == 200

        response = staff_client.get(url)
        assert response.status_code == 302

    def test_profile_page(self, admin_client):
        url = reverse('accounts:profile')
        response = admin_client.get(url)
        assert response.status_code == 200


@pytest.mark.django_db
class TestUserAPI:
    @pytest.fixture
    def api_client(self):
        return APIClient()

    def test_login_api(self, api_client):
        user = User.objects.create_user(
            email='api@test.com',
            username='apiuser',
            password='ApiPass123'
        )
        url = reverse('api-login')
        response = api_client.post(url, {'email': 'api@test.com', 'password': 'ApiPass123'}, format='json')
        assert response.status_code == 200
        assert 'user' in response.data

    def test_login_invalid(self, api_client):
        url = reverse('api-login')
        response = api_client.post(url, {'email': 'wrong@test.com', 'password': 'wrong'}, format='json')
        assert response.status_code == 400

    def test_current_user(self, api_client):
        user = User.objects.create_user(
            email='me@test.com',
            username='meuser',
            password='Test1234'
        )
        api_client.force_authenticate(user=user)
        url = reverse('api-me')
        response = api_client.get(url)
        assert response.status_code == 200
        assert response.data['email'] == 'me@test.com'
