Job Portal for Freshers:
     A Django-based web application designed for freshers to browse job listings, authenticate, and apply with resume uploads.

Submitted By:
  Aishwarya Saini (`aishwarya-saini-dev`)

Key Features
- User authentication (login, registration, session handling)
- Foreign key relationships connecting users, jobs, and applications
- Resume / file upload support
- Candidate application tracking

Setup & Run Locally
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
