from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'ADMIN', _('System Administrator')
        MANAGER = 'MANAGER', _('Manager')
        STAFF = 'STAFF', _('Department Staff')

    email = models.EmailField(_('email address'), unique=True)
    role = models.CharField(
        _('role'),
        max_length=20,
        choices=Role.choices,
        default=Role.STAFF,
    )
    department = models.ForeignKey(
        'departments.Department',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_('department'),
    )
    phone = models.CharField(_('phone'), max_length=20, blank=True)
    is_active = models.BooleanField(_('active'), default=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')
        ordering = ['-date_joined']

    def __str__(self):
        return f'{self.get_full_name()} ({self.get_role_display()})'

    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN

    @property
    def is_manager(self):
        return self.role == self.Role.MANAGER

    @property
    def is_staff_user(self):
        return self.role == self.Role.STAFF

    def has_module_permission(self, module_name):
        permissions = {
            self.Role.ADMIN: ['users', 'departments', 'production', 'inventory',
                              'analytics', 'reports', 'dashboard', 'notifications', 'auditlogs', 'settings'],
            self.Role.MANAGER: ['dashboard', 'analytics', 'production', 'inventory',
                                'reports', 'notifications'],
            self.Role.STAFF: ['production', 'inventory'],
        }
        return module_name in permissions.get(self.role, [])
