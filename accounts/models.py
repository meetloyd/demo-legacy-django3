from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user with company and role fields."""
    company = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    role = models.CharField(max_length=20, default='user',
                            choices=[('user', 'User'), ('admin', 'Admin'), ('manager', 'Manager')])
    stripe_customer_id = models.CharField(max_length=50, blank=True, null=True)

    # Old pattern: custom manager method instead of queryset
    class Meta:
        db_table = 'users'

    def get_full_name(self):
        return f'{self.first_name} {self.last_name}'.strip() or self.username

    @property
    def is_premium(self):
        """Check if user has an active subscription."""
        return hasattr(self, 'subscription') and self.subscription.is_active
