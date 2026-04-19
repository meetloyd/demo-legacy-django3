import json
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings


@csrf_exempt
def stripe_webhook(request):
    """Old pattern: manual Stripe webhook handling (no library, raw JSON)."""
    if request.method != 'POST':
        return HttpResponse(status=405)

    try:
        payload = json.loads(request.body)
        event_type = payload.get('type')

        if event_type == 'invoice.paid':
            # Old pattern: inline business logic in webhook handler
            invoice_data = payload['data']['object']
            customer_id = invoice_data.get('customer')
            amount = invoice_data.get('amount_paid', 0) / 100

            from accounts.models import User
            from .models import Invoice

            try:
                user = User.objects.get(stripe_customer_id=customer_id)
                Invoice.objects.create(
                    user=user,
                    stripe_invoice_id=invoice_data.get('id', ''),
                    amount=amount,
                    status='paid',
                )
            except User.DoesNotExist:
                print(f'[WARN] No user for Stripe customer {customer_id}')

        return HttpResponse(status=200)
    except json.JSONDecodeError:
        return HttpResponse(status=400)
