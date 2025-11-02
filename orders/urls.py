from django.urls import path
from .views import OrderListView, OrderCreateView

app_name = "orders"

urlpatterns = [
    path("", OrderListView.as_view(), name="list"),
    path("create/", OrderCreateView.as_view(), name="create"),
]
