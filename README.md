# Smart Internship Management System (DTI412 Lab 05 & Lab 06)

## Setup (Windows PowerShell)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py shell   # create groups: Student, Lecturer, Admin
python manage.py runserver
```

Create a `.env` file (copy `.env.example`) with your own SECRET_KEY and DEBUG.

## Lab 06: REST API (Django REST Framework)

Endpoints:

- `GET, POST  /api/v1/internships/`
- `GET, PUT, PATCH, DELETE  /api/v1/internships/<id>/`

Authentication: Basic Auth or session login (`/api-auth/login/`).

Tested with Postman: GET 200, POST 201, PUT 200, DELETE 204.

### Extra challenges (completed)

- **A:** nested `student` output (`username`, `email`, `role`)
- **B:** filter by status, for example `/api/v1/internships/?status=approved`
- **C:** `start_date` validation (cannot be in the past) with a computed `end_date`