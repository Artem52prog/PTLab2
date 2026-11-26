"""Модели приложения shop."""

from django.db import models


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


class Purchase(models.Model):
    """Факт покупки товара."""

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="purchases",
        verbose_name="Товар",
    )
    person = models.CharField("Покупатель", max_length=200)
    address = models.CharField("Адрес доставки", max_length=200)
    date = models.DateTimeField("Дата покупки", auto_now_add=True)

    class Meta:
        ordering = ["-date", "-id"]
        verbose_name = "Покупка"
        verbose_name_plural = "Покупки"

    def __str__(self) -> str:
        return f"{self.person} — {self.product}"
