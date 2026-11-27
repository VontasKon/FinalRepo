
from django.db import models
from django.utils.text import slugify
from django.conf import settings

class Category(models.Model):

    name = models.CharField(max_length=100)

    slug = models.SlugField(
        max_length=120,
        unique=True,
        blank=True
    )

    description = models.TextField(blank=True)

    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subcategories'
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class Product(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='products'
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    sku = models.CharField(
        max_length=50,
        unique=True
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock = models.PositiveIntegerField(default=0)

    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class DiceDetails(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='dice_details'
    )

    sides = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    material = models.CharField(
        max_length=100,
        blank=True
    )

    number_of_dice = models.PositiveIntegerField(
        default=1
    )

    def __str__(self):
        return f'Dice details: {self.product.name}'



class MiniatureDetails(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='miniature_details'
    )

    material = models.CharField(
        max_length=100,
        blank=True
    )

    scale = models.CharField(
        max_length=50,
        blank=True
    )

    is_painted = models.BooleanField(default=False)

    def __str__(self):
        return f'Miniature details: {self.product.name}'



class BookDetails(models.Model):

    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        related_name='book_details'
    )

    author = models.CharField(
        max_length=150,
        blank=True
    )

    publisher = models.CharField(
        max_length=150,
        blank=True
    )

    isbn = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True
    )

    page_count = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f'Book details: {self.product.name}'





class Review(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='product_reviews'
    )

    rating = models.PositiveSmallIntegerField()

    title = models.CharField(max_length=150)

    comment = models.TextField()

    is_approved = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['product', 'user'],
                name='one_review_per_user_product'
            ),
            models.CheckConstraint(
                condition=models.Q(rating__gte=1) &
                          models.Q(rating__lte=5),
                name='review_rating_between_1_and_5'
            )
        ]

    def __str__(self):
        return f'{self.product.name} - {self.rating}/5'
