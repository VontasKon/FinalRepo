from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from catalog.models import Product
from .models import Cart, CartItem

@login_required
def cart(request):
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )
    items = cart.items.select_related('product')
    total = sum(item.subtotal for item in items)
    return render(request, 'orders/cart.html', {
        'items': items,
        'total': total,
    })



@login_required
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id,
        is_active=True
    )
    if request.POST.get('source') == 'cart':
        destination = redirect('orders:cart')
    else:
        destination = redirect(
            'catalog:product_detail',
            product_slug=product.slug
        )
    if product.stock < 1:
        messages.error(request, 'Product is out of stock.')
        return destination

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )
    item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )
    if not created:
        if item.quantity < product.stock:
            item.quantity += 1
            item.save()
        else:
            messages.error(request, 'Not enough stock.')
    return destination

@login_required
@require_POST
def remove_from_cart(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )
    item.delete()
    return redirect('orders:cart')

@login_required
@require_POST
def decrease_quantity(request, product_id):
    product = get_object_or_404(
        Product,
        id=product_id
    )
    item = CartItem.objects.filter(
        cart__user=request.user,
        product=product
    ).first()
    if item:
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
    if request.POST.get('source') == 'cart':
        return redirect('orders:cart')
    return redirect(
        'catalog:product_detail',
        product_slug=product.slug
    )