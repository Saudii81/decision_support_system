import pytest
from django.urls import reverse
from model_bakery import baker
from .models import AuditLog
from .utils import log_audit_action
from apps.accounts.models import User


@pytest.mark.django_db
class TestAuditLogModel:
    def test_create_audit_log(self):
        user = baker.make(User)
        log = AuditLog.objects.create(
            user=user,
            action='LOGIN',
            model_name='User',
            description='User logged in',
        )
        assert log.action == 'LOGIN'
        assert str(log)


@pytest.mark.django_db
class TestAuditLogViews:
    def test_audit_log_list_admin(self):
        user = baker.make(User, role=User.Role.ADMIN, is_staff=True, is_superuser=True)
        client = type('Client', (), {})()
        from django.test import Client
        client = Client()
        client.force_login(user)
        baker.make(AuditLog, _quantity=5, user=user)
        url = reverse('auditlogs:list')
        response = client.get(url)
        assert response.status_code == 200

    def test_audit_log_list_staff_no_access(self):
        user = baker.make(User, role=User.Role.STAFF)
        from django.test import Client
        client = Client()
        client.force_login(user)
        url = reverse('auditlogs:list')
        response = client.get(url)
        assert response.status_code == 302

    def test_log_audit_action(self):
        user = baker.make(User)
        log_audit_action(user, 'LOGIN', 'User', description='Test login')
        assert AuditLog.objects.count() == 1
        assert AuditLog.objects.first().action == 'LOGIN'
