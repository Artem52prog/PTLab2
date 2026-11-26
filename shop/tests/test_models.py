"""Модульные тесты моделей приложения shop."""

from django.db import IntegrityError, transaction
from django.test import TestCase

from shop.models import Customer, Product, Purchase


class ProductTests(TestCase):
    """Тесты модели товара."""

    def test_str_contains_name_and_price(self) -> None:
        product = Product.objects.create(name="Холодильник", price=45000)
        self.assertEqual(str(product), "Холодильник (45000 руб.)")

    def test_default_ordering_by_id(self) -> None:
        first = Product.objects.create(name="Товар A", price=100)
        second = Product.objects.create(name="Товар B", price=200)
        self.assertEqual(list(Product.objects.all()), [first, second])


class CustomerTests(TestCase):
    """Тесты модели покупателя и накопительной логики."""

    def setUp(self) -> None:
        self.customer = Customer.objects.create(
            name="Иванов Иван Иванович")
        self.vacuum = Product.objects.create(name="Пылесос", price=12500)
        self.iron = Product.objects.create(name="Утюг", price=3400)

    def test_str_returns_name(self) -> None:
        self.assertEqual(str(self.customer), "Иванов Иван Иванович")

    def test_total_spent_is_zero_without_purchases(self) -> None:
        self.assertEqual(self.customer.total_spent(), 0)
        self.assertEqual(self.customer.current_discount(), 0)

    def test_total_spent_sums_all_purchases(self) -> None:
        Purchase.objects.create(
            customer=self.customer, product=self.vacuum,
            quantity=1, address="ул. Мира, 1")
        Purchase.objects.create(
            customer=self.customer, product=self.iron,
            quantity=2, address="ул. Мира, 1")
        self.assertEqual(self.customer.total_spent(), 12500 + 6800)

    def test_current_discount_uses_accumulated_sum(self) -> None:
        Purchase.objects.create(
            customer=self.customer, product=self.vacuum,
            quantity=4, address="ул. Мира, 1")
        self.assertEqual(self.customer.total_spent(), 50000)
        self.assertEqual(self.customer.current_discount(), 15)

    def test_duplicate_name_is_forbidden(self) -> None:
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Customer.objects.create(name="Иванов Иван Иванович")


class PurchaseTests(TestCase):
    """Тесты модели покупки."""

    def setUp(self) -> None:
        self.customer = Customer.objects.create(
            name="Петров Петр Петрович")
        self.tv = Product.objects.create(name="Телевизор", price=30000)

    def test_full_price_without_quantity(self) -> None:
        purchase = Purchase.objects.create(
            customer=self.customer, product=self.tv, quantity=1,
            address="ул. Ленина, 5")
        self.assertEqual(purchase.full_price, 30000)

    def test_full_price_multiplies_by_quantity(self) -> None:
        purchase = Purchase.objects.create(
            customer=self.customer, product=self.tv, quantity=3,
            address="ул. Ленина, 5")
        self.assertEqual(purchase.full_price, 90000)

    def test_final_price_uses_applied_discount(self) -> None:
        purchase = Purchase.objects.create(
            customer=self.customer, product=self.tv, quantity=1,
            address="ул. Ленина, 5", discount_percent=10)
        self.assertEqual(purchase.final_price, 27000)

    def test_str_contains_customer_and_product(self) -> None:
        purchase = Purchase.objects.create(
            customer=self.customer, product=self.tv, quantity=2,
            address="ул. Ленина, 5")
        self.assertIn("Петров Петр Петрович", str(purchase))
        self.assertIn("Телевизор", str(purchase))
