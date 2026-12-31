# 🎓 Smart Internship Management System

**Course:** DTI412 Special Topic in Application Development  

## 🛠 Tech Stack
- Python 3.10+
- Django 5.2
- Django REST Framework
- django-filter
- python-dotenv
- Git and GitHub

## 🚀 Getting Started

### 1. Clone and install
```powershell
git clone https://github.com/Shreja819/Smart-Internship-Management-System.git
cd Smart-Internship-Management-System
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure environment variables
Copy the example file, then set your own values in `.env`:
```powershell
copy .env.example .env
```
```
SECRET_KEY=your-secret-key
DEBUG=True
```

### 3. Set up the database and run
```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/login/

---

## 🔐 Lab 05: Authentication, Access Control and Security

### Features
- Custom user model with `student_id` and `faculty`
- Session-based login and logout
- Protected dashboard
- Role-based access control using Django Groups
- Role-specific dashboard content
- Custom 403 Access Denied page
- Secrets kept in `.env`, which is excluded from Git

### User Roles
| Role | Access |
|---|---|
| Student | Own requests and student dashboard |
| Lecturer | Reviews requests through `/lecturer/` |
| Admin | Manages users, roles and settings through `/admin/` |

### Create the Groups
```powershell
python manage.py shell -c "from django.contrib.auth.models import Group; [Group.objects.get_or_create(name=n) for n in ('Student', 'Lecturer', 'Admin')]"
```

### Pages
| URL | Purpose | Access |
|---|---|---|
| `/login/` | Sign in | Everyone |
| `/logout/` | Sign out | Logged-in users |
| `/dashboard/` | Dashboard | Logged-in users |
| `/lecturer/` | Lecturer dashboard | Lecturers and superusers |
| `/admin/` | Administration | Staff |

---

## 🔌 Lab 06: REST API with Django REST Framework

### Endpoints
| Method | URL | Purpose |
|---|---|---|
| GET | `/api/v1/internships/` | List requests |
| POST | `/api/v1/internships/` | Create a request |
| GET | `/api/v1/internships/{id}/` | View one request |
| PUT | `/api/v1/internships/{id}/` | Update a request |
| DELETE | `/api/v1/internships/{id}/` | Delete a request |

### Advanced Challenges
- **Nested serializer:** shows the student's username, email and role.
- **Filtering:** `/api/v1/internships/?status=approved`
- **Validation:** the start date must be earlier than the end date.

---

## ⚙️ Lab 07: CRUD API with ViewSets and Routers

### Features
- `StudentProfile` and `InternshipRequest` models in the `lab07` app
- GPA and date validation
- `ModelViewSet` with `DefaultRouter`
- Custom approve and reject actions

### Endpoints
| Method | URL | Purpose |
|---|---|---|
| GET, POST | `/api/v1/students/` | List or create students |
| GET, PUT, PATCH, DELETE | `/api/v1/students/{id}/` | Manage one student |
| GET, POST | `/api/v1/requests/` | List or create requests |
| GET, PUT, PATCH, DELETE | `/api/v1/requests/{id}/` | Manage one request |
| POST | `/api/v1/requests/{id}/approve/` | Approve (staff only) |
| POST | `/api/v1/requests/{id}/reject/` | Reject (staff only) |

### Advanced Challenges
- **Writable nested serializer:** create or update a profile through `student_detail`.
- **Search and filter:** `?status=APPROVED` and `?search=TechCorp`
- **Permissions:** `IsStudentOrReadOnly` allows only the owner to edit or delete a record.