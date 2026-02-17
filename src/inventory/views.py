from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

# List Products
def product_list(request):
    products = Product.objects.all()
    return render(request, 'inventory/product_list.html', {'products': products})

# Add Product
def add_product(request):
    form = ProductForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'inventory/product_form.html', {'form': form})
from django.db.models import Sum
from .models import Product, StockTransaction
from .forms import ProductForm, StockTransactionForm


# -----------------------
# Dashboard
# -----------------------
def dashboard(request):
    products = Product.objects.all()

    total_stock_value = sum(p.stock_value for p in products)

    low_stock_products = [
        p for p in products if p.is_low_stock
    ]

    context = {
        'products': products,
        'total_stock_value': total_stock_value,
        'low_stock_products': low_stock_products,
    }

    return render(request, 'inventory/dashboard.html', context)


# -----------------------
# Stock Entry
# -----------------------
def stock_entry(request):
    form = StockTransactionForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('dashboard')

    return render(request, 'inventory/stock_entry.html', {'form': form})
