"""Модульные тесты представлений приложения shop."""

from django.test import TestCase
from django.urls import reverse

from shop.discounts import discount_percent
from shop.models import Customer, Product, Purchase


class IndexViewTests(TestCase):
    """Тесты главной страницы каталога."""

    def test_index_is_accessible_and_lists_products(self) -> None:
        Product.objects.create(name="Холодильник Indesit", price=45000)
        response = self.client.get(reverse("shop:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Холодильник Indesit")
        self.assertContains(response, "45000")

    def test_index_without_products(self) -> None:
        response = self.client.get(reverse("shop:index"))
        self.assertContains(response, "Товары пока не добавлены")


class PurchaseViewTests(TestCase):
    """Тесты оформления покупки."""

    def setUp(self) -> None:
        self.vacuum = Product.objects.create(
            name="Пылесос Samsung", price=12500)

    def buy_url(self, product=None) -> str:
        product = product or self.vacuum
        return reverse("shop:buy", args=[product.id])

    def test_purchase_form_is_accessible(self) -> None:
        response = self.client.get(self.buy_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Пылесос Samsung")

    def test_unknown_product_returns_404(self) -> None:
        response = self.client.get(reverse("shop:buy", args=[9999]))
        self.assertEqual(response.status_code, 404)

    def test_purchase_creates_customer_and_purchase(self) -> None:
        response = self.client.post(self.buy_url(), {
            "product": self.vacuum.id,
            "customer_name": "Иванов Иван Иванович",
            "quantity": 1,
            "address": "ул. Мира, 1",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Иванов Иван Иванович")
        purchase = Purchase.objects.get()
        self.assertEqual(purchase.quantity, 1)
        self.assertEqual(purchase.discount_percent, 0)
        self.assertEqual(purchase.full_price, 12500)
        self.assertEqual(purchase.final_price, 12500)
        self.assertEqual(Customer.objects.count(), 1)

    def test_second_purchase_gets_accumulated_discount(self) -> None:
        customer = Customer.objects.create(name="Петров Петр Петрович")
        Purchase.objects.create(
            customer=customer, product=self.vacuum, quantity=1,
            address="ул. Мира, 1")
        self.assertEqual(discount_percent(customer.total_spent()), 5)

        response = self.client.post(self.buy_url(), {
            "product": self.vacuum.id,
            "customer_name": "Петров Петр Петрович",
            "quantity": 4,
            "address": "ул. Мира, 1",
        })
        self.assertEqual(response.status_code, 200)
        purchase = Purchase.objects.latest("id")
        self.assertEqual(purchase.discount_percent, 5)
        self.assertEqual(purchase.full_price, 50000)
        self.assertEqual(purchase.final_price, 47500)
        self.assertEqual(Customer.objects.count(), 1)

    def test_purchase_ignores_submitted_product(self) -> None:
        other = Product.objects.create(name="Утюг", price=3400)
        self.client.post(self.buy_url(), {
            "product": other.id,
            "customer_name": "Сидоров Сидор Сидорович",
            "quantity": 2,
            "address": "ул. Садовая, 7",
        })
        purchase = Purchase.objects.get()
        self.assertEqual(purchase.product, self.vacuum)
        self.assertEqual(purchase.address, "ул. Садовая, 7")
        self.assertEqual(purchase.full_price, 25000)

    def test_invalid_quantity_does_not_create_purchase(self) -> None:
        response = self.client.post(self.buy_url(), {
            "product": self.vacuum.id,
            "customer_name": "Иванов Иван Иванович",
            "quantity": 0,
            "address": "ул. Мира, 1",
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Purchase.objects.exists())
        self.assertFalse(Customer.objects.exists())


class CustomerViewTests(TestCase):
    """Тесты страниц учёта покупателей."""

    def setUp(self) -> None:
        self.iron = Product.objects.create(name="Утюг Philips", price=3400)
        self.customer = Customer.objects.create(
            name="Сидоров Сидор Сидорович")

    def test_customer_list_shows_sum_and_discount(self) -> None:
        Purchase.objects.create(
            customer=self.customer, product=self.iron, quantity=2,
            address="ул. Садовая, 7")
        response = self.client.get(reverse("shop:customer_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Сидоров Сидор Сидорович")
        self.assertContains(response, "6800")
        self.assertContains(response, "5 %")

    def test_customer_list_without_customers(self) -> None:
        Customer.objects.all().delete()
        response = self.client.get(reverse("shop:customer_list"))
        self.assertContains(response, "Покупателей пока нет")

    def test_customer_detail_shows_purchases(self) -> None:
        Purchase.objects.create(
            customer=self.customer, product=self.iron, quantity=3,
            address="ул. Садовая, 7", discount_percent=5)
        response = self.client.get(
            reverse("shop:customer_detail", args=[self.customer.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Утюг Philips")
        self.assertContains(response, "10200")
        self.assertContains(response, "9690")
        self.assertContains(response, "5 %")

    def test_customer_detail_without_purchases(self) -> None:
        response = self.client.get(
            reverse("shop:customer_detail", args=[self.customer.id]))
        self.assertContains(response, "Покупок пока нет")

    def test_unknown_customer_returns_404(self) -> None:
        response = self.client.get(
            reverse("shop:customer_detail", args=[9999]))
        self.assertEqual(response.status_code, 404)
