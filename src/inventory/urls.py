from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('stock-entry/', views.stock_entry, name='stock_entry'),
]
