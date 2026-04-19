from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Q
from django.utils import timezone
from datetime import timedelta


@login_required
def dashboard_view(request):
    """Main dashboard with metrics. Uses Django ORM aggregation + template rendering."""
    user = request.user
    now = timezone.now()
    thirty_days_ago = now - timedelta(days=30)

    # Old pattern: complex queryset in view (should be in a service)
    from billing.models import Subscription, Invoice

    stats = {
        'total_invoices': Invoice.objects.filter(user=user).count(),
        'unpaid_invoices': Invoice.objects.filter(user=user, status='unpaid').count(),
        'revenue_30d': Invoice.objects.filter(
            user=user, status='paid', paid_at__gte=thirty_days_ago
        ).aggregate(total=Sum('amount'))['total'] or 0,
        'subscription_active': Subscription.objects.filter(
            user=user, is_active=True
        ).exists(),
    }

    # Old pattern: pass raw data to template for jQuery chart rendering
    monthly_revenue = []
    for i in range(6):
        month_start = now.replace(day=1) - timedelta(days=30 * i)
        month_end = (month_start + timedelta(days=32)).replace(day=1)
        total = Invoice.objects.filter(
            user=user, status='paid',
            paid_at__gte=month_start, paid_at__lt=month_end
        ).aggregate(total=Sum('amount'))['total'] or 0
        monthly_revenue.append({
            'month': month_start.strftime('%b %Y'),
            'total': float(total),
        })

    return render(request, 'dashboard/index.html', {
        'stats': stats,
        'monthly_revenue': monthly_revenue,
    })
