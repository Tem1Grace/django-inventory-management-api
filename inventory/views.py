from django.shortcuts import render
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
)

from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import (
    SearchFilter,
    OrderingFilter
)
from django_filters.rest_framework import DjangoFilterBackend

from accounts.permissions import (
    IsAdministrator,
    IsStaffOrAdministrator
)

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer

# Create your views here.
class ProductListCreateAPIView(ListCreateAPIView):
    queryset = Product.objects.select_related('category').all()
    serializer_class = ProductSerializer

    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]

    search_fields = [
        'name',
        'description',
        'category__name',
    ]

    filterset_fields = [
        'category',
        'price',
    ]

    ordering_fields = [
        'name',
        'price',
        'created_at',
    ]

    ordering = ['name']

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]

        return [IsStaffOrAdministrator()]

class ProductDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH']:
            return[IsStaffOrAdministrator()]

        if self.request.method == 'DELETE':
            return [IsAdministrator()]
        
        return [IsAuthenticated()]

class CategoryListCreateAPIView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]

        return [IsAdministrator()]

class CategoryDetailAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get_permissions(self):
        if self.request.method == ['PUT', 'PATCH', 'DELETE']:
            return [IsAdministrator()]

        return [IsAuthenticated()]