
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Category, Product
from analytics.services import record_product_view #hi

def index(request):

    categories = Category.objects.filter(
        parent__isnull=True
    ).order_by('name')

    context = {
        'categories': categories,
    }

    return render(request, 'catalog/index.html', context)

def shop(request, category_slug=None):
    categories = Category.objects.filter(
        parent__isnull=True
    ).prefetch_related('subcategories').order_by('name')
    products = Product.objects.filter(
        is_active=True
    ).select_related('category').order_by('name')

    selected_category = None

    if category_slug:
        selected_category = get_object_or_404(
            Category,
            slug=category_slug
        )
        products = products.filter(
            Q(category=selected_category) | Q(category__parent=selected_category)
        )
    context = {
        'categories': categories,
        'products': products,
        'selected_category': selected_category,
    }
    return render(request, 'catalog/shop.html', context)
def product_detail(request, product_slug):
    product = get_object_or_404(
        Product.objects.select_related(
            'category',
            'category__parent'
        ),
        slug=product_slug,
        is_active=True
    )
    # Record successful product page visits
    if request.method == 'GET':
        record_product_view(request, product)
    context = {
        'product': product,}
    return render(
        request,
        'catalog/product_detail.html',
        context
    )
