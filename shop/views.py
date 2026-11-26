"""Представления приложения shop (контроллеры MVC)."""

from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic.edit import CreateView

from .models import Product, Purchase


def index(request):
    """Главная страница: список товаров магазина."""
    products = Product.objects.all()
    return render(request, "shop/index.html", {"products": products})


class PurchaseCreate(CreateView):
    """Оформление покупки выбранного товара."""

    model = Purchase
    fields = ["product", "person", "address"]

    def form_valid(self, form):
        self.object = form.save()
        return HttpResponse(
            f"Спасибо за покупку, {self.object.person}!")
