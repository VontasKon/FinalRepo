
from django.conf import settings
from django.db import models
from catalog.models import Product


class ProductView(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='product_views'
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='views'
    )

    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.product.name} viewed'
