"""Представления приложения shop (контроллеры MVC)."""

from django.shortcuts import get_object_or_404, render
from django.views.generic.edit import CreateView

from .forms import PurchaseForm
from .models import Customer, Product, Purchase


def index(request):
    """Главная страница: список товаров магазина."""
    products = Product.objects.all()
    return render(request, "shop/index.html", {"products": products})


def customer_list(request):
    """Список покупателей с накопленными суммами и скидками."""
    customers = Customer.objects.prefetch_related("purchases__product")
    rows = [
        {
            "customer": customer,
            "total_spent": customer.total_spent(),
            "discount": customer.current_discount(),
        }
        for customer in customers
    ]
    return render(request, "shop/customer_list.html", {"rows": rows})


def customer_detail(request, customer_id: int):
    """Карточка покупателя: покупки, сумма и текущая скидка."""
    customer = get_object_or_404(Customer, pk=customer_id)
    purchases = customer.purchases.select_related("product").all()
    context = {
        "customer": customer,
        "purchases": purchases,
        "total_spent": customer.total_spent(),
        "discount": customer.current_discount(),
    }
    return render(request, "shop/customer_detail.html", context)


class PurchaseCreate(CreateView):
    """Оформление покупки выбранного товара."""

    model = Purchase
    form_class = PurchaseForm
    template_name = "shop/purchase_form.html"

    def get_product(self) -> Product:
        """Товар, для которого оформляется покупка."""
        return get_object_or_404(Product, pk=self.kwargs["product_id"])

    def get_initial(self) -> dict:
        initial = super().get_initial()
        initial["product"] = self.get_product()
        initial["quantity"] = 1
        return initial

    def get_context_data(self, **kwargs) -> dict:
        context = super().get_context_data(**kwargs)
        context["product"] = self.get_product()
        return context

    def form_valid(self, form):
        """ Создать покупателя при необходимости и сохранить покупку
        с накопленной скидкой, рассчитанной по предыдущим покупкам.
        """
        customer, _ = Customer.objects.get_or_create(
            name=form.cleaned_data["customer_name"])
        percent = customer.current_discount()

        form.instance.customer = customer
        form.instance.product = self.get_product()
        form.instance.discount_percent = percent
        self.object = form.save()

        context = {
            "customer": customer,
            "purchase": self.object,
            "discount": percent,
            "full_price": self.object.full_price,
            "final_price": self.object.final_price,
            "total_spent": customer.total_spent(),
            "next_discount": customer.current_discount(),
        }
        return render(self.request, "shop/purchase_success.html", context)
