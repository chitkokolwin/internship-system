# Smart Internship Management System

A role-based university internship placement and approval web application built with **Django 5.2** for **DTI412 Special Topic in Application Development (Lab 05)**. The system implements a custom user model, session authentication, Django Group Role-Based Access Control (RBAC), environment secret protection, and end-to-end internship request workflows[cite: 1, 8].

---

## Features

### Core Security & Authentication (Parts 1–7)
* **Custom User Model (`accounts.CustomUser`):** Subclasses `AbstractUser` prior to initial migrations to store university-specific fields (`student_id` and `faculty`)[cite: 1, 3].
* **Session Authentication:** Secure login (`/login/`), logout (`/logout/`), and `@login_required` route protection[cite: 1, 4].
* **Role-Based Access Control (RBAC):** Enforces authorization across three system roles (`Student`, `Lecturer`, and `Admin`) using Django Groups, raising `403 Forbidden` (`PermissionDenied`) for unauthorized access to `/lecturer/`.
* **Environment Secret Protection:** Isolates `SECRET_KEY` and `DEBUG` in an uncommitted `.env` file loaded via `python-dotenv`[cite: 1, 6].

### Extended Modules (Challenges A–D)
* **Profile Page (`/profile/`):** Authenticated view displaying the user's full name, username, email, `student_id`, `faculty`, join date, and assigned RBAC role.
* **Student Registration (`/register/`):** Public registration form (`CustomUserCreationForm`) capturing `student_id` and `faculty` and automatically assigning new accounts to the `Student` group.
* **Dynamic Dashboard (`/dashboard/`):** Dynamically renders role-specific workspaces:
  * **Student:** *My Internship Requests* tracker and quick submission link[cite: 8].
  * **Lecturer:** *Review Queue* with inline **Approve** and **Reject** controls[cite: 8].
  * **Admin:** *Admin Control Center* displaying user/role metrics, recent registrations, and administrative shortcuts[cite: 8].
* **Internship Request Workflow (`InternshipRequest`):** Full request lifecycle allowing Students to submit applications (`/requests/new/`), Lecturers to approve or reject submissions (`/dashboard/` and `/lecturer/`), and Admins to manage all records and bulk actions in `/admin/`[cite: 8].

---

## Tech Stack

* **Backend:** Python 3.10+, Django 5.2[cite: 1]
* **Database:** SQLite (`db.sqlite3`)[cite: 7]
* **Configuration:** `python-dotenv`[cite: 1]
* **Frontend:** Django Templates + Custom Responsive CSS

---

## Project Structure

```text
internship-system/
├── accounts/
│   ├── migrations/
│   ├── templates/accounts/
│   │   ├── base.html
│   │   ├── create_request.html
│   │   ├── dashboard.html
│   │   ├── lecturer_dashboard.html
│   │   ├── login.html
│   │   ├── profile.html
│   │   └── register.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── .env                  # Excluded from Git
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt