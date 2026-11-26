"""Модульные тесты моделей приложения shop."""

from django.test import TestCase

from shop.models import Product, Purchase


class ProductTests(TestCase):
    """Тесты модели товара."""

    def setUp(self) -> None:
        Product.objects.create(name="Холодильник", price=45000)
        Product.objects.create(name="Утюг", price=3400)

    def test_correctness_types(self) -> None:
        product = Product.objects.get(name="Холодильник")
        self.assertIsInstance(product.name, str)
        self.assertIsInstance(product.price, int)

    def test_correctness_data(self) -> None:
        self.assertEqual(
            Product.objects.get(name="Холодильник").price, 45000)
        self.assertEqual(Product.objects.get(name="Утюг").price, 3400)

    def test_str_contains_name_and_price(self) -> None:
        product = Product.objects.get(name="Утюг")
        self.assertEqual(str(product), "Утюг (3400 руб.)")


class PurchaseTests(TestCase):
    """Тесты модели покупки."""

    def setUp(self) -> None:
        self.product = Product.objects.create(name="Пылесос", price=12500)
        self.purchase = Purchase.objects.create(
            product=self.product,
            person="Иванов Иван Иванович",
            address="ул. Мира, 1",
        )

    def test_correctness_types(self) -> None:
        purchase = Purchase.objects.get(pk=self.purchase.pk)
        self.assertIsInstance(purchase.person, str)
        self.assertIsInstance(purchase.address, str)
        self.assertIsNotNone(purchase.date)

    def test_correctness_data(self) -> None:
        purchase = Purchase.objects.get(pk=self.purchase.pk)
        self.assertEqual(purchase.person, "Иванов Иван Иванович")
        self.assertEqual(purchase.address, "ул. Мира, 1")
        self.assertEqual(purchase.product, self.product)

    def test_str_contains_person(self) -> None:
        self.assertIn("Иванов Иван Иванович", str(self.purchase))
