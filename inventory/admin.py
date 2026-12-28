from django.contrib import admin
from .models import Category, Product, InventoryRecord

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'created_at')
    search_fields = ('name',)
    ordering = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'created_at', 'updated_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description', 'category__name')
    ordering = ('name',)
    readonly_fields = ('created_at', 'updated_at')

@admin.register(InventoryRecord)
class InventoryRecordAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'transaction_type', 'created_at',)
    list_filter = ('transaction_type', 'created_at',)
    search_fields = ('product__name', 'note',)
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)
