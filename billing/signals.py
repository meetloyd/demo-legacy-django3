from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Invoice


# Old pattern: Django signals for side effects (hard to trace, hard to test)
@receiver(post_save, sender=Invoice)
def invoice_saved(sender, instance, created, **kwargs):
    """Send notification when invoice is paid."""
    if not created and instance.status == 'paid':
        # Old pattern: inline notification logic
        user = instance.user
        print(f'[NOTIFICATION] Invoice {instance.id} paid by {user.email} - ${instance.amount}')

        # Update subscription if needed
        try:
            sub = user.subscription
            if not sub.is_active:
                sub.is_active = True
                sub.save()
        except Exception:
            pass
