Smart Internship Management System (DT1412 - Lab 05)

A secure web application built with Django 5.x for managing university student internship applications, featuring custom user authentication, Role-Based Access Control (RBAC), and environment secret protection.

Key Features

Custom User Model (CustomUser): Extends Django's AbstractUser with university-specific fields (student_id and faculty).

Session Authentication: Secure login, logout, and @login_required protected dashboard workflows.

Role-Based Access Control (RBAC): Enforces group-based authorization (Student, Lecturer, Admin) with 403 Forbidden protection on restricted routes (/lecturer/).

Environment Secret Management: Protects sensitive credentials (SECRET_KEY, DEBUG) using python-dotenv and an excluded .env file.

Tech Stack

Backend: Python 3.10+, Django 5.x

Frontend: HTML5, Bootstrap 5

Database: SQLite3 (Development)

Security & Configuration: python-dotenv, Django Auth & Groups

Local Setup & Installation

1. Clone the Repository

git clone https://github.com/chitkokolwin/internship-system.git
cd internship-system


2. Create & Activate Virtual Environment

Windows (PowerShell):

python -m venv venv
.\venv\Scripts\Activate.ps1


macOS / Linux:

python3 -m venv venv
source venv/bin/activate


3. Install Dependencies

python -m pip install -r requirements.txt


4. Configure Environment Variables

Create a .env file in the root directory (next to manage.py) and add:

SECRET_KEY=django-insecure-smart-internship-key-2026-secure
DEBUG=True


5. Run Migrations & Create Superuser

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser


6. Initialize RBAC Roles (Groups)

python manage.py shell


from django.contrib.auth.models import Group

Group.objects.get_or_create(name="Student")
Group.objects.get_or_create(name="Lecturer")
Group.objects.get_or_create(name="Admin")
exit()


7. Start the Development Server

python manage.py runserver


Access the application at:

Login: http://127.0.0.1:8000/login/

Dashboard: http://127.0.0.1:8000/dashboard/

Lecturer Portal: http://127.0.0.1:8000/lecturer/

Admin Panel: http://127.0.0.1:8000/admin/

Project Structure

internship-system/
├── accounts/               # Authentication, CustomUser model, RBAC views & templates
├── config/                 # Core Django settings and root URL routing
├── .gitignore              # Excludes venv/, .env, db.sqlite3, and cache files
├── manage.py               # Django CLI utility
├── README.md               # Project documentation
└── requirements.txt        # Pinned Python dependencies
