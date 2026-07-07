from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings


class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('INFO', _('Information')),
        ('SUCCESS', _('Success')),
        ('WARNING', _('Warning')),
        ('DANGER', _('Critical')),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications',
        verbose_name=_('user'),
    )
    title = models.CharField(_('title'), max_length=200)
    message = models.TextField(_('message'))
    notification_type = models.CharField(
        _('type'), max_length=20, choices=NOTIFICATION_TYPES, default='INFO'
    )
    is_read = models.BooleanField(_('is read'), default=False)
    link = models.CharField(_('link'), max_length=500, blank=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)

    class Meta:
        verbose_name = _('notification')
        verbose_name_plural = _('notifications')
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.title} - {self.user.email}'
