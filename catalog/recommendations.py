from django.db.models import Count
from .models import Product

def get_top_products(user):
    products = Product.objects.filter(
        is_active=True
    ).annotate(
        total_views=Count('views')
    ).order_by('-total_views', 'id')

    if user.is_authenticated:
        viewed_categories = user.product_views.values_list(
            'product__category_id',
            flat=True
        ).distinct()
        recommended = products.filter(
            category_id__in=viewed_categories
        )
        if recommended.count() >= 3:
            return recommended[:3]
    return products[:3]