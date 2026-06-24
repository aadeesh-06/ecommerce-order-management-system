from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('products/', views.product_list, name='product_list'),
    path('products/add/', views.product_create, name='product_create'),
    path('products/<int:pk>/edit/', views.product_update, name='product_update'),
    path('products/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('customers/', views.customer_list, name='customer_list'),
    path('customers/add/', views.customer_create, name='customer_create'),
    path('customers/<int:pk>/edit/', views.customer_update, name='customer_update'),
    path('customers/<int:pk>/delete/', views.customer_delete, name='customer_delete'),
    path('cart/', views.cart_list, name='cart_list'),
    path('cart/add/', views.cart_create, name='cart_create'),
    path('cart/<int:pk>/delete/', views.cart_delete, name='cart_delete'),
    path('checkout/<int:customer_id>/', views.checkout, name='checkout'),
    path('orders/', views.order_list, name='order_list'),
    path('reports/', views.sales_report, name='sales_report'),
]
