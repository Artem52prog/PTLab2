"""Формы приложения shop."""

from django import forms

from .models import Purchase


class PurchaseForm(forms.ModelForm):
    """Форма оформления покупки.

    Помимо полей модели покупатель указывает своё имя: если покупатель
    с таким именем уже есть в базе, используется существующая запись,
    иначе создаётся новый покупатель.
    """

    customer_name = forms.CharField(
        label="Ваше ФИО",
        max_length=200,
        strip=False,
        help_text="Покупатель с таким именем уже может быть в базе — "
                  "тогда продолжится накопление скидки.",
    )

    class Meta:
        model = Purchase
        fields = ["product", "quantity", "address"]
        widgets = {"product": forms.HiddenInput()}
        labels = {
            "quantity": "Количество",
            "address": "Адрес доставки",
        }

    def clean_customer_name(self) -> str:
        """Убрать лишние пробелы и проверить, что имя не пустое."""
        name = self.cleaned_data["customer_name"].strip()
        if not name:
            raise forms.ValidationError("Укажите ФИО покупателя")
        return name

    def clean_quantity(self) -> int:
        """Количество товара должно быть не меньше единицы."""
        quantity = self.cleaned_data["quantity"]
        if quantity < 1:
            raise forms.ValidationError(
                "Количество должно быть не меньше 1")
        return quantity
