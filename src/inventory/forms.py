from django import forms
from .models import Product, StockTransaction


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'product_code',
            'product_name',
            'category',
            'unit_price',
            'reorder_level',
            'supplier'
        ]
class StockTransactionForm(forms.ModelForm):
    class Meta:
        model = StockTransaction
        fields = [
            'product',
            'transaction_type',
            'quantity',
            'remarks'
        ]
from .models import StockTransaction

class StockTransactionForm(forms.ModelForm):
    class Meta:
        model = StockTransaction
        fields = [
            'product',
            'transaction_type',
            'quantity',
            'remarks'
        ]
