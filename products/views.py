from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Product


class ProductListView(ListView):
    model = Product
    template_name = "products/product_list.html"
    context_object_name = "products"


class ProductDetailView(DetailView):
    model = Product
    template_name = "products/product_detail.html"


class AdminOrSellerRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        user = self.request.user
        return user.is_authenticated and getattr(user, "role", "") in [
            "admin",
            "seller",
        ]


class ProductCreateView(LoginRequiredMixin, AdminOrSellerRequiredMixin, CreateView):
    model = Product
    template_name = "products/product_form.html"
    fields = ["name", "slug", "description", "price", "available"]
    success_url = reverse_lazy("products:list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, AdminOrSellerRequiredMixin, UpdateView):
    model = Product
    template_name = "products/product_form.html"
    fields = ["name", "slug", "description", "price", "available"]
    success_url = reverse_lazy("products:list")

    def get_queryset(self):
        user = self.request.user
        if getattr(user, "role", "") == "seller":
            return Product.objects.filter(created_by=user)
        return Product.objects.all()
