from django.urls import path
from . import views
app_name = 'orders'
urlpatterns = [
    path('cart/', views.cart, name='cart'),
    path(
        'cart/add/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'),
    path(
        'cart/remove/<int:item_id>/',
        views.remove_from_cart,
        name='remove_from_cart'),
    path(
    'cart/decrease/<int:product_id>/',
    views.decrease_quantity,
    name='decrease_quantity'),
    path('checkout/', views.checkout, name='checkout'),
    ]
