from django.contrib import admin

from .models import CartItem, Product, SellRequest


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_active', 'created_at')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    fields = ('name', 'slug', 'category', 'price', 'description', 'image', 'is_active')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'session_key', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('product__name', 'session_key')
    ordering = ('-created_at',)


@admin.register(SellRequest)
class SellRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'product', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone', 'product__name')
    ordering = ('-created_at',)
