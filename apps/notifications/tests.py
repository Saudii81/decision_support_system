import pytest
from django.urls import reverse
from model_bakery import baker
from .models import Notification
from apps.accounts.models import User


@pytest.mark.django_db
class TestNotificationModel:
    def test_create_notification(self):
        user = baker.make(User)
        notification = Notification.objects.create(
            user=user,
            title='Test Notification',
            message='This is a test',
            notification_type='INFO',
        )
        assert not notification.is_read
        assert str(notification) == 'Test Notification - ' + user.email


@pytest.mark.django_db
class TestNotificationViews:
    def test_notification_list(self, client):
        user = baker.make(User)
        baker.make(Notification, user=user, _quantity=5)
        client.force_login(user)
        url = reverse('notifications:list')
        response = client.get(url)
        assert response.status_code == 200

    def test_mark_all_read(self, client):
        user = baker.make(User)
        baker.make(Notification, user=user, is_read=False, _quantity=3)
        client.force_login(user)
        url = reverse('notifications:mark_all_read')
        response = client.get(url)
        assert response.status_code == 302
        assert Notification.objects.filter(user=user, is_read=False).count() == 0
