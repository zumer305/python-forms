# Django Student Management Project - Documentation

## 📋 Project Overview

This is a Django web application for managing student records with CRUD (Create, Read, Update, Delete) operations.

---

## 🏗️ Project Structure

```
myproject/
├── db.sqlite3                 # Database file (SQLite)
├── manage.py                  # Django management script
│
├── myproject/                 # Main project configuration folder
│   ├── __init__.py
│   ├── asgi.py               # ASGI configuration (for async servers)
│   ├── wsgi.py               # WSGI configuration (for production servers)
│   ├── settings.py           # Project settings (database, apps, etc.)
│   └── urls.py               # Main URL routing
│
├── students/                  # Django app for student management
│   ├── __init__.py
│   ├── admin.py              # Django admin configuration
│   ├── apps.py               # App configuration
│   ├── models.py             # Database models (Student model)
│   ├── views.py              # View functions/classes (logic)
│   ├── forms.py              # Django forms (form validation)
│   ├── urls.py               # App-specific URL routing
│   ├── tests.py              # Unit tests
│   │
│   └── migrations/           # Database migrations (schema changes)
│       ├── __init__.py
│       └── 0001_initial.py   # First migration file
│
└── templates/                # HTML templates
    ├── create.html           # Form to create new student
    ├── list.html             # Display all students
```

---

## 🔧 Step-by-Step Setup & Execution

### Step 1: Project Initialization

```bash
# Create new Django project
python -m django startproject myproject
cd myproject

# Create new Django app
python manage.py startapp students
```

**What happens**:

- `myproject/` folder created with project configuration
- `students/` app folder created for student management feature

---

### Step 2: Database Setup

```bash
# Create database
python manage.py migrate
```

**What happens**:

- `db.sqlite3` file created
- Default Django tables initialized (users, admin, etc.)

---

### Step 3: Create Student Model

**File**: `students/models.py`

- Defines the `Student` database table structure
- Fields: name, email, phone, enrollment_date, etc.
- When saved → data stored in `db.sqlite3`

---

### Step 4: Create Database Migration

```bash
# Create migration file
python manage.py makemigrations
```

**What happens**:

- `students/migrations/0001_initial.py` created
- This file contains instructions for creating the Student table

---

### Step 5: Apply Migration

```bash
# Apply the migration to database
python manage.py migrate
```

**What happens**:

- Student table created in `db.sqlite3`
- Database schema updated

---

### Step 6: Create Django Forms

**File**: `students/forms.py`

- `StudentForm` class created
- Handles form validation and rendering
- Used in templates to create/edit students

---

### Step 7: Create Views (Business Logic)

**File**: `students/views.py`

- `student_list` view → displays all students (list.html)
- `student_create` view → form to add new student (create.html)
- Connects models and templates together

---

### Step 8: Configure URL Routing

**File**: `students/urls.py`

- Maps URLs to views
- Example: `/students/` → `student_list` view
- Example: `/students/create/` → `student_create` view

**File**: `myproject/urls.py`

- Includes app URLs
- Makes app URLs accessible

---

### Step 9: Create HTML Templates

**File**: `templates/list.html`

- Displays all students in a table
- Shows name, email, phone, enrollment date
- Links to create, edit, delete, view student

**File**: `templates/create.html`

- Form to add new student
- Uses `StudentForm`
- Submit button creates student and redirects to list

---

### Step 10: Register App in Settings

**File**: `myproject/settings.py`

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'students',  # ← Add this
]
```

**What happens**: Django now knows about the `students` app

---

### Step 11: Configure Admin Panel

**File**: `students/admin.py`

```python
admin.site.register(Student)
```

**What happens**:

- Student model appears in Django admin
- Can manage students via `/admin/` URL

---

### Step 12: Run Development Server

```bash
python manage.py runserver
```

**Access**:

- Main site: `http://127.0.0.1:8000/`
- Students list: `http://127.0.0.1:8000/students/`
- Create student: `http://127.0.0.1:8000/students/create/`
- Admin panel: `http://127.0.0.1:8000/admin/`

---

## 📊 Data Flow Diagram

```
User Request (Browser)
        ↓
   urls.py (Route mapping)
        ↓
   views.py (Business logic)
        ↓
   models.py (Database query)
        ↓
   db.sqlite3 (Data storage)
        ↓
   templates/ (HTML rendering)
        ↓
Response (Browser display)
```

---

## 🔄 Complete User Journey

1. **User visits** `http://localhost:8000/students/`
2. **Request** goes to `urls.py` → routes to `student_list` view
3. **View** queries Student model → gets all students from database
4. **Data** passed to `list.html` template
5. **HTML** renders student table in browser
6. **User clicks** "Add Student" button
7. **Redirects** to `http://localhost:8000/students/create/`
8. **Form** displayed using `StudentForm` in `create.html`
9. **User fills** form and clicks Submit
10. **Form validates** data
11. **Student created** in database via model
12. **Redirect** back to student list
13. **New student** now visible in list

---

## 📁 Key Files Explained

| File          | Purpose                  |
| ------------- | ------------------------ |
| `manage.py`   | Django command-line tool |
| `settings.py` | Project configuration    |
| `urls.py`     | URL routing              |
| `models.py`   | Database structure       |
| `views.py`    | Application logic        |
| `forms.py`    | Form validation          |
| `templates/`  | HTML files               |
| `db.sqlite3`  | Database                 |
| `migrations/` | Database change history  |

---

## 🚀 Common Commands

```bash
# Run server
python manage.py runserver

# Create superuser (admin)
python manage.py createsuperuser

# Open Django shell
python manage.py shell

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic
```

---

## ✅ What's Working Now

✓ Database created and configured  
✓ Student model defined  
✓ Student form created  
✓ Views for listing and creating students  
✓ URL routing configured  
✓ Templates for display  
✓ Admin panel ready

---

**Last Updated**: May 12, 2026
