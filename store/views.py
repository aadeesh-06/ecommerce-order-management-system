from decimal import Decimal
from django.db import connection
from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer, Product, CartItem, Order, OrderItem
from .forms import CustomerForm, ProductForm, CartItemForm


def dashboard(request):
    context = {
        'customer_count': Customer.objects.count(),
        'product_count': Product.objects.count(),
        'cart_count': CartItem.objects.count(),
        'order_count': Order.objects.count(),
    }
    return render(request, 'store/dashboard.html', context)


def product_list(request):
    products = Product.objects.all().order_by('name')
    return render(request, 'store/product_list.html', {'products': products})


def product_create(request):
    form = ProductForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'store/form.html', {'form': form, 'title': 'Add Product'})


def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, instance=product)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('product_list')
    return render(request, 'store/form.html', {'form': form, 'title': 'Edit Product'})


def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'store/confirm_delete.html', {'object': product, 'title': 'Delete Product'})


def customer_list(request):
    customers = Customer.objects.all().order_by('name')
    return render(request, 'store/customer_list.html', {'customers': customers})


def customer_create(request):
    form = CustomerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'store/form.html', {'form': form, 'title': 'Add Customer'})


def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'store/form.html', {'form': form, 'title': 'Edit Customer'})


def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')
    return render(request, 'store/confirm_delete.html', {'object': customer, 'title': 'Delete Customer'})


def cart_list(request):
    cart_items = CartItem.objects.select_related('customer', 'product').all().order_by('customer__name')
    customers = Customer.objects.all()
    return render(request, 'store/cart_list.html', {'cart_items': cart_items, 'customers': customers})


def cart_create(request):
    form = CartItemForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('cart_list')
    return render(request, 'store/form.html', {'form': form, 'title': 'Add Item to Cart'})


def cart_delete(request, pk):
    cart_item = get_object_or_404(CartItem, pk=pk)
    if request.method == 'POST':
        cart_item.delete()
        return redirect('cart_list')
    return render(request, 'store/confirm_delete.html', {'object': cart_item, 'title': 'Remove Cart Item'})


def checkout(request, customer_id):
    customer = get_object_or_404(Customer, pk=customer_id)
    cart_items = CartItem.objects.select_related('product').filter(customer=customer)

    if not cart_items.exists():
        return redirect('cart_list')

    total = Decimal('0.00')
    for item in cart_items:
        total += item.product.price * item.quantity

    order = Order.objects.create(customer=customer, total_amount=total)

    for item in cart_items:
        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )
        item.product.stock = max(0, item.product.stock - item.quantity)
        item.product.save()

    cart_items.delete()
    return redirect('order_list')


def order_list(request):
    orders = Order.objects.select_related('customer').all().order_by('-order_date')
    return render(request, 'store/order_list.html', {'orders': orders})


def sales_report(request):
    sql = """
    SELECT p.name, p.category, SUM(oi.quantity) AS total_sold,
           SUM(oi.quantity * oi.price) AS total_revenue
    FROM store_product p
    JOIN store_orderitem oi ON p.id = oi.product_id
    GROUP BY p.id, p.name, p.category
    ORDER BY total_revenue DESC
    """

    with connection.cursor() as cursor:
        cursor.execute(sql)
        columns = [col[0] for col in cursor.description]
        report_rows = [dict(zip(columns, row)) for row in cursor.fetchall()]

    return render(request, 'store/sales_report.html', {'report_rows': report_rows, 'sql': sql})
