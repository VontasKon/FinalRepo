
from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.index, name='index'), #forgetting the commas here every time i added something new, gave me a big headache
    path('shop/' , views.shop, name='shop'),
    path('shop/category/<slug:category_slug>/', views.shop, name='category' ),
    path('shop/product/<slug:product_slug>/', views.product_detail , name='product_detail'),
]
