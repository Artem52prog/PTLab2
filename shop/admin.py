"""Регистрация моделей магазина в административной панели Django."""

from django.contrib import admin

from .models import Customer, Product, Purchase


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Настройки отображения товаров в админке."""

    list_display = ("id", "name", "price")
    search_fields = ("name",)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    """Настройки отображения покупателей в админке."""

    list_display = ("id", "name", "created_at")
    search_fields = ("name",)


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    """Настройки отображения покупок в админке."""

    list_display = (
        "id", "customer", "product", "quantity",
        "discount_percent", "date",
    )
    list_filter = ("discount_percent", "product")
    search_fields = ("customer__name", "product__name")
