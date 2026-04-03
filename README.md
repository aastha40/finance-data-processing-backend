# Finance Data Processing Backend

## Overview

This project is a backend API built using **FastAPI** to manage financial data such as income and expenses.

The system allows users to:

* Create and manage users
* Add financial records
* View financial records
* Get a dashboard summary of income and expenses

This project demonstrates basic backend development concepts like **API creation, database connection, and CRUD operations.**

---

## Tech Stack

* Python
* FastAPI
* SQLAlchemy
* SQLite
* Pydantic
* Uvicorn

---

## Project Structure


finance-data-processing-backend

main.py
database.py
models.py
schemas.py
auth.py
requirements.txt

routes/
    user_routes.py
    record_routes.py
    dashboard_routes.py

---

## Features

### User Management

* Create new users
* View users
* Update user status
* Delete users

User roles:

* Admin
* Analyst
* Viewer

---

### Financial Records

Users can manage financial records including:

* Amount
* Type (Income or Expense)
* Category
* Date
* Notes

Available operations:

* Create record
* View records
* Update record
* Delete record

---

### Dashboard

The dashboard API provides a summary of:

* Total Income
* Total Expense
* Net Balance

---

## How to Run the Project

### 1. Clone the repository

git clone https://github.com/your-username/finance-data-processing-backend.git

### 2. Navigate to the project folder

cd finance-data-processing-backend

### 3. Install dependencies

pip install -r requirements.txt

### 4. Run the server

uvicorn main:app --reload

---

## API Documentation

After running the server, open the following URL in your browser:

http://127.0.0.1:8000/docs

You can test all APIs directly from this interface.
