
from django.contrib import admin

from .models import (
    Cart,
    CartItem,
    Order,
    OrderItem,
)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'user__username',
        'user__email',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):

    list_display = (
        'cart',
        'product',
        'quantity',
        'added_at',
    )

    search_fields = (
        'product__name',
        'cart__user__username',
    )

    readonly_fields = ('added_at',)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'full_name',
        'total',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
        'country',
    )

    search_fields = (
        'user__username',
        'full_name',
        'email',
        'postal_code',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    date_hierarchy = 'created_at'


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        'order',
        'product_name',
        'unit_price',
        'quantity',
    )

    search_fields = (
        'product_name',
        'order__email',
    )
