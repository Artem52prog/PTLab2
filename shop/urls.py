"""Маршруты приложения shop."""

from django.urls import path

from . import views

app_name = "shop"

urlpatterns = [
    path("", views.index, name="index"),
    path("buy/<int:product_id>/", views.PurchaseCreate.as_view(),
         name="buy"),
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/<int:customer_id>/", views.customer_detail,
         name="customer_detail"),
]
