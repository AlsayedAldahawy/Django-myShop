from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Order, OrderItem
from products.models import Product


class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = "orders/order_list.html"
    context_object_name = "orders"

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class OrderCreateView(LoginRequiredMixin, CreateView):
    model = Order
    fields = []
    success_url = reverse_lazy("orders:list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        response = super().form_valid(form)

        product_id = self.request.POST.get("product_id")
        quantity = int(self.request.POST.get("quantity", 1))
        product = Product.objects.get(id=product_id)
        OrderItem.objects.create(order=self.object, product=product, quantity=quantity)

        return response
