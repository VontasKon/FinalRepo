from .models import ProductView

def record_product_view(request, product):
    user = None
    if request.user.is_authenticated:
        user = request.user
    ProductView.objects.create(
        user=user,
        product=product
    )
