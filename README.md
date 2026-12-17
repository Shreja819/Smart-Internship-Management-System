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