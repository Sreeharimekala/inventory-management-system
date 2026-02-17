from django.contrib import admin
from .models import Product, Supplier, StockTransaction


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'product_code',
        'product_name',
        'category',
        'unit_price',
        'reorder_level',
        'supplier',
        'current_stock'   # show calculated stock
    )
    search_fields = ('product_code', 'product_name')
