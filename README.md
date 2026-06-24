# E-Commerce Order Management System

A Django + SQL project for interview explanation.

## Features

- Product listing
- Product CRUD
- Customer CRUD
- Cart management
- Checkout/order placement
- SQL sales report using JOIN, GROUP BY, SUM

## Main database tables

- Customer
- Product
- CartItem
- Order
- OrderItem

## Important SQL concepts shown

- Primary Key
- Foreign Key
- CRUD
- JOIN
- GROUP BY
- SUM
- COUNT

## Run

```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```
