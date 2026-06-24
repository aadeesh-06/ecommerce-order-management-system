from django.contrib import admin
from .models import Customer, Product, CartItem, Order, OrderItem

admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
