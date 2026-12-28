from django.urls import path
from .views import (
    ProductListCreateAPIView,
    ProductDetailAPIView,
    CategoryListCreateAPIView,
    CategoryDetailAPIView,
)

urlpatterns = [
    path(
        'products/',
        ProductListCreateAPIView.as_view(),
        name='product_list_create'
    ),

    path(
        'products/<int:pk>',
        ProductDetailAPIView.as_view(),
        name='product_detail'
    ),

    path(
        'categories/',
        CategoryListCreateAPIView.as_view(),
        name='category_list_create'
    ),

    path(
        'categories/<int:pk>',
        CategoryDetailAPIView.as_view(),
        name='category_detail'
    )
]