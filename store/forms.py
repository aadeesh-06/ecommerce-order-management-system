from django import forms
from .models import Customer, Product, CartItem


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['name', 'email', 'phone']


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'category', 'price', 'stock']


class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ['customer', 'product', 'quantity']
