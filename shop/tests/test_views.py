"""Модульные тесты представлений приложения shop."""

from django.test import TestCase
from django.urls import reverse

from shop.models import Product, Purchase


class IndexViewTests(TestCase):
    """Тесты главной страницы каталога."""

    def test_webpage_accessibility(self) -> None:
        response = self.client.get(reverse("shop:index"))
        self.assertEqual(response.status_code, 200)

    def test_index_lists_products(self) -> None:
        Product.objects.create(name="Холодильник Indesit", price=45000)
        response = self.client.get(reverse("shop:index"))
        self.assertContains(response, "Холодильник Indesit")


class PurchaseCreateTests(TestCase):
    """Тесты оформления покупки."""

    def setUp(self) -> None:
        self.product = Product.objects.create(name="Утюг", price=3400)

    def test_form_is_accessible(self) -> None:
        response = self.client.get(
            reverse("shop:buy", args=[self.product.id]))
        self.assertEqual(response.status_code, 200)

    def test_purchase_is_created(self) -> None:
        response = self.client.post(
            reverse("shop:buy", args=[self.product.id]),
            {
                "product": self.product.id,
                "person": "Иванов Иван Иванович",
                "address": "ул. Мира, 1",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(
            Purchase.objects.filter(person="Иванов Иван Иванович").exists())
        self.assertContains(response, "Иванов Иван Иванович")
