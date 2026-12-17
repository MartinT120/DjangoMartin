from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("product/<int:id>/", views.product_detail, name="product_detail"),
    path("category/<int:id>/", views.category_products, name="category_products"),
    path("categories/", views.category_list, name="category_list"),
    path("add/", views.product_add, name="product_add"),
    path("product/<int:id>/edit/", views.product_edit, name="product_edit"),
    path("product/<int:id>/delete/", views.product_delete, name="product_delete"),
]
