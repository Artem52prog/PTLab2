"""Маршруты приложения shop."""

from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.index, name="index"),
    path("buy/<int:product_id>/", views.PurchaseCreate.as_view(),
         name="buy"),
]
