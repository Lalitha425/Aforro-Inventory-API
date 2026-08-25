# Aforro Inventory API

## Overview

Inventory and Order Management REST API built with Django REST Framework.

## Features

- Store management
- Product and category management
- Inventory tracking
- Order creation
- Stock validation
- Confirmed and rejected orders
- Inventory deduction
- Product search
- Product autocomplete
- Redis caching
- Celery background tasks
- Swagger/OpenAPI documentation
- Automated tests
- Dummy data generator
- Docker support

## Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- PostgreSQL
- Redis
- Celery
- Docker
- drf-spectacular

## Setup

Create a virtual environment:

```bash
python -m venv env_name
```
Activate Virtual Environment on Windows

PowerShell:

.\env_name\Scripts\Activate.ps1

If PowerShell execution policy prevents activation, use Command Prompt:

env_name\Scripts\activate.bat
Install Dependencies
pip install -r requirements.txt
Run Migrations
python manage.py migrate

#  Generate Dummy Data
python manage.py seed_data

The seed command generates:

10+ categories
1000+ products
20+ stores
At least 300 inventory products per store
Start Django Locally
python manage.py runserver

# Redis Caching
Redis is used to cache product autocomplete responses.

The autocomplete API is:

GET /products/autocomplete/?q=lap

Autocomplete results are cached for 5 minutes.

When cached data is available, the response is returned from Redis instead of querying the database.

Product changes invalidate the autocomplete cache to prevent stale autocomplete results.

# Celery

Celery is configured to use Redis as the message broker.

Start Redis
docker run -d --name aforro-redis -p 6379:6379 redis:7
Start Celery Worker

From the project directory:

celery -A Inventory worker --pool=solo -l info

The --pool=solo option is used for running the Celery worker on Windows.

# Trigger Inventory Summary Task
The project includes an asynchronous inventory summary task.

from orders.tasks import generate_inventory_summary

result = generate_inventory_summary.delay(1)

The .delay() method sends the task to Redis, and the Celery worker processes it asynchronously.

The task returns:

Store ID
Total number of products
Total inventory quantity

Example result:

{
    "store_id": 1,
    "total_products": 300,
    "total_quantity": 29723
}

# Docker
Docker Compose starts the following services:

Django API
PostgreSQL
Redis
Celery worker
Build and Start
docker compose up --build
Stop Services
docker compose down
Swagger / OpenAPI

# Swagger UI:
http://127.0.0.1:8000/swagger/

# OpenAPI schema:
http://127.0.0.1:8000/schema/

Swagger UI provides an interactive interface for testing the API endpoints.

# API Examples
Create Order
POST /orders/
Content-Type: application/json

Request:

{
    "store_id": 1,
    "items": [
        {
            "product_id": 1,
            "quantity_requested": 2
        }
    ]
}
Inventory
GET /inventory/1/
Store Orders
GET /stores/1/orders/
Product Search
GET /products/search/?q=laptop
Product Autocomplete
GET /products/autocomplete/?q=lap

# Order Processing
When an order is created:

The requested products are checked against store inventory.
If any product has insufficient stock, the order is rejected.
No inventory is deducted for a rejected order.
If all requested products are available, inventory quantities are deducted.
The order is marked as confirmed.
The entire operation is performed inside a database transaction.

# Testing
Run the automated tests:

python manage.py test

The project contains 3 automated tests covering:

Successful order confirmation and inventory deduction
Rejection when requested stock is insufficient
Product autocomplete

All 3 tests pass.

# Postman
The Postman collection is available at:

Aforro-Inventory-API.postman_collection.json

The collection contains requests for testing the API endpoints.

# Scalability Considerations
Redis caching reduces repeated database queries for autocomplete.
Celery moves background processing away from the API request cycle.
PostgreSQL provides a production-oriented relational database option.
Database queries should use appropriate indexes and query optimization.
Pagination prevents large result sets from being returned in a single response.
Docker Compose separates the API, database, Redis, and Celery worker services.