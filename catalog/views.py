
from django.shortcuts import render
from .models import Category, Product #this allows us to access the existing databse models belogning to the catalog app


def index(request):
    categories = Category.objects.filter(
        parent__isnull=True
    ).order_by('name')
    context = {
        'categories': categories,
    }
    return render(request, 'catalog/index.html', context)


def shop(request):
    products = Product.objects.filter(
        is_active=True #only retrieve hthe active products
    ).select_related('category').order_by('name')
    context = {
        'products': products,
    }
    return render(request, 'catalog/shop.html', context)
