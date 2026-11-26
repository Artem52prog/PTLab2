"""Регистрация моделей магазина в административной панели Django."""

from django.contrib import admin

from .models import Product, Purchase


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Настройки отображения товаров в админке."""

    list_display = ("id", "name", "price")
    search_fields = ("name",)


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    """Настройки отображения покупок в админке."""

    list_display = ("id", "product", "person", "address", "date")
    search_fields = ("person", "product__name")
