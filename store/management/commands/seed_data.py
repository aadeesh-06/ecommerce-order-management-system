from django.core.management.base import BaseCommand
from store.models import Customer, Product, CartItem, Order, OrderItem


class Command(BaseCommand):
    help = 'Creates sample e-commerce data'

    def handle(self, *args, **kwargs):
        OrderItem.objects.all().delete()
        Order.objects.all().delete()
        CartItem.objects.all().delete()
        Customer.objects.all().delete()
        Product.objects.all().delete()

        c1 = Customer.objects.create(name='Aadeesh Chandrasekar', email='aadeesh@example.com', phone='9876543210')
        c2 = Customer.objects.create(name='Rahul Kumar', email='rahul@example.com', phone='9876500000')

        p1 = Product.objects.create(name='Laptop Bag', category='Accessories', price=1200.00, stock=20)
        p2 = Product.objects.create(name='Keyboard', category='Electronics', price=900.00, stock=15)
        p3 = Product.objects.create(name='Notebook', category='Stationery', price=80.00, stock=100)

        CartItem.objects.create(customer=c1, product=p1, quantity=1)
        CartItem.objects.create(customer=c1, product=p2, quantity=2)
        CartItem.objects.create(customer=c2, product=p3, quantity=5)

        self.stdout.write(self.style.SUCCESS('Sample e-commerce data created successfully.'))
