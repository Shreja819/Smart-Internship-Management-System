# Smart Internship Management System (DTI412 Lab 05)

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
