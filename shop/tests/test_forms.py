"""Модульные тесты формы оформления покупки."""

from django.test import TestCase

from shop.forms import PurchaseForm
from shop.models import Product


class PurchaseFormTests(TestCase):
    """Тесты формы PurchaseForm."""

    def setUp(self) -> None:
        self.product = Product.objects.create(name="Утюг", price=3400)

    def valid_data(self, **overrides) -> dict:
        data = {
            "product": self.product.id,
            "customer_name": "Петров Петр Петрович",
            "quantity": 2,
            "address": "ул. Ленина, 1",
        }
        data.update(overrides)
        return data

    def test_form_is_valid_with_correct_data(self) -> None:
        form = PurchaseForm(data=self.valid_data())
        self.assertTrue(form.is_valid(), form.errors)

    def test_customer_name_is_trimmed(self) -> None:
        form = PurchaseForm(data=self.valid_data(
            customer_name="  Петров Петр Петрович  "))
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(
            form.cleaned_data["customer_name"], "Петров Петр Петрович")

    def test_blank_customer_name_is_invalid(self) -> None:
        form = PurchaseForm(data=self.valid_data(customer_name="   "))
        self.assertFalse(form.is_valid())
        self.assertIn("customer_name", form.errors)

    def test_missing_customer_name_is_invalid(self) -> None:
        data = self.valid_data()
        del data["customer_name"]
        form = PurchaseForm(data=data)
        self.assertFalse(form.is_valid())
        self.assertIn("customer_name", form.errors)

    def test_zero_quantity_is_invalid(self) -> None:
        form = PurchaseForm(data=self.valid_data(quantity=0))
        self.assertFalse(form.is_valid())
        self.assertIn("quantity", form.errors)

    def test_negative_quantity_is_invalid(self) -> None:
        form = PurchaseForm(data=self.valid_data(quantity=-1))
        self.assertFalse(form.is_valid())
        self.assertIn("quantity", form.errors)

    def test_product_field_is_hidden(self) -> None:
        form = PurchaseForm()
        self.assertEqual(
            form.fields["product"].widget.__class__.__name__, "HiddenInput")
