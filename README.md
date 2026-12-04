# CRUD CLI Application

A simple command-line Order Management System built with Python and Microsoft SQL Server. This project started as a hands-on way to understand how Python applications interact with relational databases.

### Features

- Create, view, search, update, and delete orders.
- Parameterized SQL queries using `pyodbc`.
- Transaction handling with commit and rollback.
- Reusable database connection management.
- Environment-based database configuration.

### Tech Stack

Python • SQL Server • pyodbc • python-dotenv

### Getting Started

1. Clone the repository.
2. Install dependencies: `pip install pyodbc python-dotenv`.
3. Create your `.env` file using `.env.example`.
4. Execute `schema.sql` in SQL Server.
5. Run the application: `python main.py`.
