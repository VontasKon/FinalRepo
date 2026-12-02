
from django.contrib import admin
from .models import Category, Product, Review


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'parent',
        'slug',
    )

    list_filter = ('parent',)
    search_fields = ('name', 'description')
    prepopulated_fields = {
        'slug': ('name',)
    }


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'sku',
        'category',
        'price',
        'stock',
        'is_active',
    )

    list_filter = (
        'category',
        'is_active',
    )

    search_fields = (
        'name',
        'sku',
        'description',
    )

    prepopulated_fields = {
        'slug': ('name',)
    }

    readonly_fields = (
        'created_at',
        'updated_at',
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):

    list_display = (
        'product',
        'user',
        'rating',
        'title',
        'is_approved',
        'created_at',
    )

    list_filter = (
        'rating',
        'is_approved',
    )

    search_fields = (
        'product__name',
        'user__username',
        'title',
        'comment',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
