from django.shortcuts import render
from django.db.models import Count, Sum
from accounts.permissions import employee_required
from .models import ProductView
from orders.models import Order, OrderItem
from accounts.models import User

@employee_required
def employee_dashboard(request):
    popular_products = ProductView.objects.filter(
        product__is_active=True
    ).values(
        'product__name'
    ).annotate(
        total_views=Count('id')
    ).order_by('-total_views')[:5]
    completed_statuses = [
        Order.Status.PAID, # this is the only status that will show up
        Order.Status.PROCESSING,
        Order.Status.SHIPPED,
        Order.Status.DELIVERED,
    ]
    top_selling_products = OrderItem.objects.filter(
        order__status__in=completed_statuses,
        product__isnull=False
    ).values(
        'product_id',
        'product__name'
    ).annotate(
        total_sold=Sum('quantity')
    ).order_by('-total_sold', 'product_id')[:5]

    top_customers = Order.objects.filter(
        status__in=completed_statuses,
        user__role=User.Role.CUSTOMER
    ).values(
        'user_id',
        'user__username'
    ).annotate(
        total_orders=Count('id')
    ).order_by('-total_orders', 'user_id')[:5]

    context = {
        'popular_products': popular_products,
        'top_selling_products': top_selling_products,
        'top_customers': top_customers,
    }

    return render(
        request,
        'analytics/employee_dashboard.html',
        context
    )