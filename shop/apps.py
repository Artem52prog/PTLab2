"""Конфигурация приложения shop."""

from django.apps import AppConfig


class ShopConfig(AppConfig):
    """Приложение «Магазин бытовой техники»."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "shop"
    verbose_name = "Магазин бытовой техники"
