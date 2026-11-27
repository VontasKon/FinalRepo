from django.db import models
from catalog.models import Product
from django.conf import settings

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



class SearchQuery(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='search_queries'
    )

    query = models.CharField(max_length=255)

    searched_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.query
