# DjangoProject - LoginSystem (Loginify)

## Assignment Overview

This repository contains a Django project built for the **Django Login System Assignment**.
The project includes:

- A **Hello World** route (`/hello/`)
- A custom user model (**UserDetails**) with:
  - `username` (Primary Key)
  - `email` (Unique)
  - `password`
- **Signup** and **Login** pages using Django templates
- **Admin panel** access (superuser)
- CRUD APIs tested using **Postman**
- Screenshots of templates + Postman responses (included in `/screenshots`)

---

## Tech Stack

- Python 3.x
- Django
- SQLite (default Django DB)

---

## Project Structure (high level)

- `LoginSystem/` → Django project settings and main URLs
- `Loginify/` → Django app (views, models, templates, app URLs)
- `screenshots/` → screenshots of templates + Postman responses (required)

---

## Setup Instructions (Mac)

### 1) Clone the repo

```bash
git clone https://github.com/<your-username>/DjangoProject.git
cd DjangoProject
```

### 2) Create & activate virtual environment (DjangoAssignment)

python3 -m venv DjangoAssignment
source DjangoAssignment/bin/activate

### 3) Install Django

python -m pip install --upgrade pip
pip install django

### 4) Run migrations

python manage.py makemigrations
python manage.py migrate

### 5) Create admin superuser

python manage.py createsuperuser

### 6) Run the server

python manage.py runserver

Server will start at:
http://127.0.0.1:8000/

Routes (Browser)
Hello World: http://127.0.0.1:8000/hello/
Signup Page: http://127.0.0.1:8000/signup/
Login Page: http://127.0.0.1:8000/login/
Admin Panel: http://127.0.0.1:8000/admin/

CRUD API Endpoints (Postman)
Base URL: http://127.0.0.1:8000

1. Get all users
   Method: GET
   URL: /api/users/

2. Get one user by email
   Method: GET
   URL: /api/users/<email>/
   Example:
   /api/users/test@gmail.com/

3. Update user by email
   Method: PUT
   URL: /api/users/<email>/update/
   Header: Content-Type: application/json
   Body (raw JSON):
   {
   "username": "new_username",
   "password": "new_password"
   }
4. Delete user by email
   Method: DELETE
   URL: /api/users/<email>/delete/

Screenshots (Required)
All required screenshots are stored in the screenshots/ folder:
Template pages:
signup.html page
login.html page
success page after login
Postman responses:
GET all users
GET user by email
PUT update user
DELETE user
