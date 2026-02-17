from django.db import models
from django.db.models import Sum


# -------------------------
# Supplier Master
# -------------------------
class Supplier(models.Model):
    supplier_code = models.CharField(max_length=50, unique=True)
    supplier_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)

    class Meta:
        db_table = 'INV_Supplier'
        ordering = ['supplier_name']

    def __str__(self):
        return self.supplier_name


# -------------------------
# Product Master
# -------------------------
class Product(models.Model):
    product_code = models.CharField(max_length=50, unique=True)
    product_name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    reorder_level = models.IntegerField(default=5)

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.CASCADE,
        related_name='products'
    )

    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'INV_Product'
        ordering = ['product_name']

    def __str__(self):
        return f"{self.product_code} - {self.product_name}"

    # -------------------------
    # Calculated Current Stock
    # -------------------------
    @property
    def current_stock(self):
        stock_in = self.stock_transactions.filter(
            transaction_type='IN'
        ).aggregate(Sum('quantity'))['quantity__sum'] or 0

        stock_out = self.stock_transactions.filter(
            transaction_type='OUT'
        ).aggregate(Sum('quantity'))['quantity__sum'] or 0

        return stock_in - stock_out

    # -------------------------
    # Total Stock Value
    # -------------------------
    @property
    def stock_value(self):
        return self.current_stock * self.unit_price

    # -------------------------
    # Low Stock Check
    # -------------------------
    @property
    def is_low_stock(self):
        return self.current_stock <= self.reorder_level


# -------------------------
# Stock Transactions
# -------------------------
class StockTransaction(models.Model):

    TRANSACTION_TYPE_CHOICES = (
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='stock_transactions'
    )

    transaction_type = models.CharField(
        max_length=3,
        choices=TRANSACTION_TYPE_CHOICES
    )

    quantity = models.IntegerField()
    transaction_date = models.DateTimeField(auto_now_add=True)
    remarks = models.CharField(max_length=200, blank=True)

    class Meta:
        db_table = 'INV_StockTransaction'
        ordering = ['-transaction_date']

    def __str__(self):
        return f"{self.product.product_code} - {self.transaction_type} - {self.quantity}"
