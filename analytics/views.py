from django.shortcuts import render
from django.db.models import Count
from accounts.permissions import employee_required
from .models import ProductView

@employee_required
def employee_dashboard(request):
    popular_products = ProductView.objects.filter(
        product__is_active=True
    ).values(
        'product__name'
    ).annotate(
        total_views=Count('id')
    ).order_by('-total_views')[:5]
    context = {
        'popular_products': popular_products,
    }
    return render(
        request,
        'analytics/employee_dashboard.html',
        context
    )
