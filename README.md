# django-inventory-management-api
# Django Inventory Management API

A RESTful Inventory Management API built with Python, Django and Django REST Framework.

## Overview

This project provides an API for managing products, categories, inventory records and user accounts.

It includes JWT authentication, role-based access control, product search, filtering, ordering and pagination.

## Features

- User registration and authentication.
- JWT access and refresh tokens.
- Password change and password reset.
- Role-based access control.
- Product and category management.
- Inventory record management.
- Product search and filtering.
- API pagination and ordering.

## Technology Stack

- Python
- Django
- Django REST Framework
- Simple JWT
- django-filter
- SQLite (development)

## User Roles

| Role | Permissions |
|---|---|
| Administrator | Full inventory management |
| Staff | Manage products and stock movements |
| Customer | View products and categories |

## Installation

1. Clone the repository:

   `git clone https://github.com/YOUR_USERNAME/django-inventory-management-api.git`

2. Enter the project directory:

   `cd django-inventory-management-api`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate the environment:

   Windows: `venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Create a `.env` file using `.env.example` as a template.

7. Run migrations:

   `python manage.py migrate`

8. Start the development server:

   `python manage.py runserver`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/products/` | List and create products |
| GET, PUT, PATCH, DELETE | `/api/products/<id>/` | Manage a product |
| GET, POST | `/api/categories/` | List and create categories |
| POST | `/api/auth/register/` | Register a user |
| POST | `/api/auth/login/` | Obtain JWT tokens |
| POST | `/api/auth/token/refresh/` | Refresh access token |

## Authentication

Protected endpoints require a JWT access token in the Authorization header:

`Authorization: Bearer <access_token>`

## Testing

API endpoints can be tested using Postman.

## Project Status

Development and testing status should be updated as features are implemented.

## Author

YOUR NAME

