from django.urls import path
from . import views

urlpatterns = [
    # produtos
    path("", views.list_products, name="list_products"),
    path("add/", views.add_product, name="add_product"),
    path("<int:pk>/", views.product_detail, name="product_detail"),

    # filtros fixos
    path("price-gt/10/", views.products_price_gt_10, name="products_price_gt_10"),
    path("stock-gt/50/", views.products_stock_gt_50, name="products_stock_gt_50"),

    # filtros com valor variável (X)
    path("price-gt/<value>/", views.products_price_gt, name="products_price_gt"),
    path("stock-lt/<value>/", views.products_stock_lt, name="products_stock_lt"),
]