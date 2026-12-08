from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from catalog.models import Product
from .models import Cart, CartItem, Order, OrderItem
from .forms import CheckoutForm
from django.db.models import F 
from decimal import Decimal
from django.db import transaction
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






#SHOPPING XART checkout

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    items = cart.items.select_related('product')

    if not items.exists():
        messages.error(
            request,
            'Your shopping cart is empty.'
        )
        return redirect('orders:cart')

    total = sum(
        (item.subtotal for item in items),
        Decimal('0.00')
    )

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():

                    locked_cart = Cart.objects.select_for_update().get(
                        id=cart.id
                    )

                    checkout_items = list(
                        locked_cart.items.select_for_update()
                        .order_by('product_id')
                    )

                    if not checkout_items:
                        raise ValueError(
                            'Your shopping cart is empty.'
                        )

                    order = form.save(commit=False)
                    order.user = request.user
                    order.status = Order.Status.PAID
                    order.subtotal = Decimal('0.00') #we do not wqant rounding errors when dealing with money, so i used decimal instead of the floating point
                    order.shipping_cost = Decimal('0.00')
                    order.total = Decimal('0.00')
                    order.save()

                    for item in checkout_items:

                        product = Product.objects.select_for_update().get(
                            id=item.product_id
                        )

                        updated = Product.objects.filter(
                            id=product.id,
                            is_active=True,
                            stock__gte=item.quantity
                        ).update(
                            stock=F('stock') - item.quantity
                        )

                        if updated != 1:
                            raise ValueError(
                                f'Insufficient stock or unavailable '
                                f'product: {product.name}'
                            )

                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            product_name=product.name,
                            unit_price=product.price,
                            quantity=item.quantity
                        )

                        order.subtotal += (
                            product.price * item.quantity
                        )

                    order.total = (
                        order.subtotal + order.shipping_cost
                    )

                    order.save()

                    locked_cart.items.filter(
                        id__in=[
                            item.id for item in checkout_items
                        ]
                    ).delete()
            except ValueError as error:
                messages.error(request, str(error))
                return redirect('orders:cart')
            messages.success(
                request,
                f'Simulated card payment successful! '
                f'Order #{order.id} has been placed.'
            )
            return redirect('accounts:dashboard')
    else:
        form = CheckoutForm(initial={
            'full_name': request.user.get_full_name(),
            'email': request.user.email,
        })

    return render(request, 'orders/checkout.html', {
        'form': form,
        'items': items,
        'total': total,
    })