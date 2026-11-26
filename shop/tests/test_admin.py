"""Тесты регистрации моделей в административной панели."""

from django.contrib import admin
from django.test import SimpleTestCase

from shop.models import Customer, Product, Purchase


class AdminRegistrationTests(SimpleTestCase):
    """Проверка, что все модели доступны в админке."""

    def test_models_are_registered(self) -> None:
        for model in (Product, Customer, Purchase):
            with self.subTest(model=model.__name__):
                self.assertIn(model, admin.site._registry)

    def test_list_display_is_configured(self) -> None:
        for model in (Product, Customer, Purchase):
            with self.subTest(model=model.__name__):
                model_admin = admin.site._registry[model]
                self.assertTrue(model_admin.list_display)
