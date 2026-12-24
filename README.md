
# Task Management System

A Task Management Web Application built with Django and PostgreSQL.

## Features

- User Registration
- User Login and Logout
- Create Tasks
- Update Tasks
- Delete Tasks
- Task Priority
- Task Status
- Task Deadline
- Search Tasks
- Filter Tasks
- Dashboard Statistics

## Technologies

- Python
- Django
- PostgreSQL
- HTML
- Bootstrap 5
- Git & GitHub

## Installation

1. Clone the repository

2. Create virtual environment

   python -m venv venv

3. Activate environment

   Windows PowerShell:

   .\venv\Scripts\Activate.ps1

4. Install dependencies

   pip install django "psycopg[binary]"

5. Configure PostgreSQL database.

6. Run migrations

   python manage.py migrate

7. Start server

   python manage.py runserver
