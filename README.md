# Lab 06: RESTful API Development with Django REST Framework (DRF)

DTI412 Special Topic in Application Development

This project extends the Smart Internship Management System from Lab 05 with a RESTful JSON API built with Django REST Framework. The API supports full CRUD on internship requests and was tested in Postman and the DRF Browsable API.

## Setup (Windows PowerShell)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Copy `.env.example` to `.env` and set your own `SECRET_KEY` and `DEBUG`. Then create the groups Student, Lecturer and Admin in `/admin/` and add your users to them.

## Implementation

| Part | What was done | File |
|---|---|---|
| 1 | Installed DRF and added `rest_framework` to `INSTALLED_APPS` | `config/settings.py` |
| 2 | `InternshipRequestSerializer` (`ModelSerializer`) | `internships/serializers.py` |
| 3 | Explicit `APIView` with `get()` and `post()` (learning example, not routed) | `internships/views_apiview.py` |
| 4 | Generic Views: `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView` | `internships/views.py` |
| 5 | URL routing and Postman testing | `internships/api_urls.py`, `config/urls.py` |

Authentication: reading is open to everyone. Creating, updating and deleting need a login (Basic Auth in Postman, or `/api-auth/login/` in the browser). The `student` field is set from the logged-in user, and `status` is read-only.

## Endpoints

| Method | Endpoint | Description | Success |
|---|---|---|---|
| GET | `/api/v1/internships/` | List all internship requests | 200 OK |
| POST | `/api/v1/internships/` | Create a request | 201 Created |
| GET | `/api/v1/internships/<id>/` | Retrieve one request | 200 OK |
| PUT | `/api/v1/internships/<id>/` | Update a request (all fields) | 200 OK |
| PATCH | `/api/v1/internships/<id>/` | Update some fields | 200 OK |
| DELETE | `/api/v1/internships/<id>/` | Delete a request | 204 No Content |

Errors: `400` for invalid data, `403` for a missing or wrong login, `404` for an id that does not exist.

## Postman Testing

### GET list
Request: `GET /api/v1/internships/`
Result: `200 OK`, returning a JSON array (`[]` when there are no requests).

### POST create
Request: `POST /api/v1/internships/`

```json
{
    "company_name": "Google",
    "position": "Backend Intern",
    "description": "Working on REST APIs",
    "start_date": "2027-06-01",
    "duration_weeks": 12
}
```

Result: `201 Created`, returning the new request with `"status": "pending"`.

### GET detail
Request: `GET /api/v1/internships/1/`
Result: `200 OK`, returning the details of request 1.

### PUT update
Request: `PUT /api/v1/internships/1/`

```json
{
    "company_name": "Microsoft",
    "position": "API Developer Intern",
    "description": "Updated description",
    "start_date": "2027-06-01",
    "duration_weeks": 16
}
```

Result: `200 OK`, returning the updated request.

### DELETE
Request: `DELETE /api/v1/internships/1/`
Result: `204 No Content`, with an empty response body.

## Lab 06: Advanced Challenges

### Challenge A: Nested Serializer Output

The API returns nested student details (username, email, role) instead of the raw student ID.

**Request:** `POST /api/v1/internships/`

```json
{
    "company_name": "Google",
    "position": "Backend Intern",
    "description": "Testing nested serializer",
    "start_date": "2027-06-01",
    "duration_weeks": 12
}
```

**Result:** `201 Created`

```json
{
    "id": 6,
    "student": {
        "username": "student1",
        "email": "shrejashrestha@gmail.com",
        "role": "Student"
    },
    "company_name": "Google",
    "position": "Backend Intern",
    "description": "Testing nested serializer",
    "start_date": "2027-06-01",
    "duration_weeks": 12,
    "end_date": "2027-08-24",
    "status": "pending"
}
```

### Challenge B: Query Parameter Filtering

`get_queryset()` filters internship requests by status. The filter is not case-sensitive.

**Request:** `GET /api/v1/internships/?status=APPROVED`

**Result:** `200 OK`, returning only approved requests (tested in Postman and the DRF Browsable API).

```json
[
    {
        "id": 4,
        "student": {
            "username": "student1",
            "email": "shrejashrestha@gmail.com",
            "role": "Student"
        },
        "company_name": "Google",
        "position": "Backend Intern",
        "description": "Testing nested serializer",
        "start_date": "2027-06-01",
        "duration_weeks": 12,
        "end_date": "2027-08-24",
        "status": "approved"
    }
]
```

### Challenge C: Serializer Field Validation

`validate()` ensures `start_date` is strictly earlier than `end_date`.

**Request:** `POST /api/v1/internships/`

```json
{
    "company_name": "Google",
    "position": "Backend Intern",
    "description": "Testing date validation",
    "start_date": "2027-06-01",
    "end_date": "2027-05-01",
    "duration_weeks": 12
}
```

**Result:** `400 Bad Request`

```json
{
    "end_date": [
        "start_date must be strictly earlier than end_date."
    ]
}
```

**Note:** `end_date` is calculated from `start_date` and `duration_weeks`. An `end_date` sent in a request is used only for validation and is not saved. The `created_at` and `updated_at` fields are omitted from the sample responses.
## Lab 07: CRUD API with DRF ModelViewSet and Routers

The `lab07` app adds `StudentProfile` and `InternshipRequest` with:
- ModelSerializers with GPA and date validation
- Nested student details in request responses
- ModelViewSets with approve and reject actions
- URL routing with DefaultRouter

### Run
```powershell
venv\Scripts\activate
python manage.py migrate
python manage.py runserver
```

### Endpoints (base: `/api/v1/`)
| Method | URL | Purpose |
|---|---|---|
| GET, POST | `students/` | List or create students |
| GET, PUT, PATCH, DELETE | `students/{id}/` | Manage one student |
| GET, POST | `requests/` | List or create requests |
| GET, PUT, PATCH, DELETE | `requests/{id}/` | Manage one request |
| POST | `requests/{id}/approve/` | Approve a request |
| POST | `requests/{id}/reject/` | Reject a request |