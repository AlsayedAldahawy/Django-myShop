from django.urls import include, path
from rest_framework.routers import DefaultRouter
from products.api_views import ProductViewSet

from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
)

router = DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")

app_name = "products"


urlpatterns = [
    path("", ProductListView.as_view(), name="list"),
    path("<slug:slug>/", ProductDetailView.as_view(), name="detail"),
    path("create/", ProductCreateView.as_view(), name="create"),
    path("<slug:slug>/edit/", ProductUpdateView.as_view(), name="edit"),
]
urlpatterns += [
    path("api/", include(router.urls)),
]
