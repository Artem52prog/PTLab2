"""Модели приложения shop.

Вариант 7: магазин бытовой техники должен вести учёт покупателей и
предоставлять накопительную скидку, зависящую от общей суммы покупок
любых товаров.
"""

from django.db import models

from .discounts import apply_discount, discount_percent


class Product(models.Model):
    """Товар магазина."""

    name = models.CharField("Название", max_length=200)
    price = models.PositiveIntegerField("Цена, руб.")

    class Meta:
        ordering = ["id"]
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self) -> str:
        return f"{self.name} ({self.price} руб.)"


class Customer(models.Model):
    """Покупатель магазина.

    Учёт покупателей позволяет накапливать статистику покупок и
    рассчитывать персональную накопительную скидку.
    """

    name = models.CharField("ФИО", max_length=200, unique=True)
    created_at = models.DateTimeField(
        "Дата регистрации", auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Покупатель"
        verbose_name_plural = "Покупатели"

    def __str__(self) -> str:
        return self.name

    def total_spent(self) -> int:
        """Общая сумма покупок покупателя без учёта скидок."""
        return sum(
            purchase.full_price for purchase in self.purchases.all()
        )

    def current_discount(self) -> int:
        """Текущая накопительная скидка покупателя в процентах."""
        return discount_percent(self.total_spent())


class Purchase(models.Model):
    """Факт покупки товара покупателем."""

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="purchases",
        verbose_name="Покупатель",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="purchases",
        verbose_name="Товар",
    )
    quantity = models.PositiveIntegerField("Количество", default=1)
    address = models.CharField("Адрес доставки", max_length=200)
    discount_percent = models.PositiveSmallIntegerField(
        "Применённая скидка, %", default=0)
    date = models.DateTimeField("Дата покупки", auto_now_add=True)

    class Meta:
        ordering = ["-date", "-id"]
        verbose_name = "Покупка"
        verbose_name_plural = "Покупки"

    def __str__(self) -> str:
        return f"{self.customer} — {self.product} x{self.quantity}"

    @property
    def full_price(self) -> int:
        """Стоимость покупки без скидки."""
        return self.product.price * self.quantity

    @property
    def final_price(self) -> int:
        """Стоимость покупки с учётом применённой скидки."""
        return apply_discount(self.full_price, self.discount_percent)
