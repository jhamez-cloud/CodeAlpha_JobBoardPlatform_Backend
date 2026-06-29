# Job Board Platform Backend API

A RESTful backend API for a Job Board Platform built with **Django** and **Django REST Framework**. The system enables employers to publish job opportunities, candidates to upload resumes and apply for jobs, and employers to manage incoming applications through a simple and well-structured API.

---

## Overview

The Job Board Platform Backend provides the server-side functionality for an online recruitment system. It exposes RESTful endpoints for managing employers, job listings, candidates, resumes, and job applications while supporting search and filtering capabilities.

The project follows a modular architecture with separate applications for each domain, making it easy to maintain and extend.

---

## Features

* Employer management
* Candidate management
* Job listing management
* Resume upload support
* Job application management
* Application status tracking
* Job search and filtering
* Nested filtering across related models
* Django Admin Panel
* Consistent API response format
* Request metadata for every API response

---

## Technology Stack

* Python 3
* Django
* Django REST Framework
* Django Filter
* SQLite (Development)
* PostgreSQL (Production Ready)

---

# Project Structure

```text
job_board_backend/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── viewsets.py
│
├── employer/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── candidate/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── joblisting/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── resume/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── application/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

# Database Models

## Employer

* id
* company_name
* email
* phone
* location
* description
* created_at

---

## Candidate

* id
* fullname
* email
* phone
* location
* created_at

---

## Job Listing

* id
* employer
* title
* description
* location
* employment_type
* salary
* deadline
* created_at

---

## Resume

* id
* candidate
* resume_file
* uploaded_at

---

## Job Application

* id
* candidate
* joblisting
* resume
* status
* applied_at

---

# API Response Format

Every endpoint returns a standardized response.

## Success Response

```json
{
    "status": "success",
    "data": {},
    "meta": {
        "request_id": "uuid",
        "timestamp": "2026-06-28T10:30:00Z",
        "version": "1.0.0"
    }
}
```

---

## Error Response

```json
{
    "status": "error",
    "errors": {
        "field": [
            "This field is required."
        ]
    },
    "meta": {
        "request_id": "uuid",
        "timestamp": "2026-06-28T10:30:00Z",
        "version": "1.0.0"
    }
}
```

---

# API Endpoints

Base URL

```
/api/v1/
```

---

## Employer

| Method | Endpoint        | Description             |
| ------ | --------------- | ----------------------- |
| GET    | /employer/      | List employers          |
| POST   | /employer/      | Create employer         |
| GET    | /employer/{id}/ | Retrieve employer       |
| PUT    | /employer/{id}/ | Update employer         |
| PATCH  | /employer/{id}/ | Partial update employer |
| DELETE | /employer/{id}/ | Delete employer         |

---

## Candidate

| Method | Endpoint         | Description              |
| ------ | ---------------- | ------------------------ |
| GET    | /candidate/      | List candidates          |
| POST   | /candidate/      | Create candidate         |
| GET    | /candidate/{id}/ | Retrieve candidate       |
| PUT    | /candidate/{id}/ | Update candidate         |
| PATCH  | /candidate/{id}/ | Partial update candidate |
| DELETE | /candidate/{id}/ | Delete candidate         |

---

## Job Listing

| Method | Endpoint          | Description        |
| ------ | ----------------- | ------------------ |
| GET    | /joblisting/      | List jobs          |
| POST   | /joblisting/      | Post new job       |
| GET    | /joblisting/{id}/ | Retrieve job       |
| PUT    | /joblisting/{id}/ | Update job         |
| PATCH  | /joblisting/{id}/ | Partial update job |
| DELETE | /joblisting/{id}/ | Delete job         |

---

## Resume

| Method | Endpoint      | Description     |
| ------ | ------------- | --------------- |
| GET    | /resume/      | List resumes    |
| POST   | /resume/      | Upload resume   |
| GET    | /resume/{id}/ | Retrieve resume |
| DELETE | /resume/{id}/ | Delete resume   |

---

## Job Application

| Method | Endpoint           | Description               |
| ------ | ------------------ | ------------------------- |
| GET    | /application/      | List applications         |
| POST   | /application/      | Apply for a job           |
| GET    | /application/{id}/ | Retrieve application      |
| PUT    | /application/{id}/ | Update application        |
| PATCH  | /application/{id}/ | Update application status |
| DELETE | /application/{id}/ | Delete application        |

---

# Filtering

The API supports filtering using query parameters.

## Job Listing Filters

| Filter                 | Example                                              |
| ---------------------- | ---------------------------------------------------- |
| title                  | `/joblisting/?title=Backend Developer`               |
| location               | `/joblisting/?location=Remote`                       |
| employment_type        | `/joblisting/?employment_type=Internship`            |
| employer__company_name | `/joblisting/?employer__company_name=Tech Solutions` |
| salary                 | `/joblisting/?salary=5000`                           |

---

## Candidate Filters

| Filter   | Example                              |
| -------- | ------------------------------------ |
| fullname | `/candidate/?fullname=John Doe`      |
| email    | `/candidate/?email=john@example.com` |

---

## Resume Filters

| Filter    | Example                |
| --------- | ---------------------- |
| candidate | `/resume/?candidate=2` |

---

## Job Application Filters

Supports filtering across related models.

| Filter              | Example                                             |
| ------------------- | --------------------------------------------------- |
| candidate           | `/application/?candidate=2`                         |
| candidate__fullname | `/application/?candidate__fullname=John Doe`        |
| joblisting          | `/application/?joblisting=5`                        |
| joblisting__title   | `/application/?joblisting__title=Backend Developer` |
| status              | `/application/?status=Pending`                      |

---

# Search

Search functionality can be enabled using Django REST Framework's `SearchFilter`.

Example:

```
GET /api/v1/application/?search=Backend
```

Example configuration:

```python
filter_backends = [DjangoFilterBackend, SearchFilter]

search_fields = [
    "candidate__fullname",
    "joblisting__title",
]
```

---

# File Uploads

Resume uploads are handled using multipart form data.

Example:

```
POST /api/v1/resume/
```

Content-Type

```
multipart/form-data
```

Body

```
candidate: 1
resume_file: resume.pdf
```

---

# Running the Project

Clone the repository

```bash
git clone https://github.com/yourusername/job-board-backend.git
```

Navigate into the project

```bash
cd job-board-backend
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Create a superuser

```bash
python manage.py createsuperuser
```

Start the development server

```bash
python manage.py runserver
```

---

# Admin Panel

The Django administration interface allows administrators to:

* Manage employers
* Manage candidates
* Create and edit job listings
* Review uploaded resumes
* Monitor job applications
* Update application statuses

Access the admin panel at:

```
http://127.0.0.1:8000/admin/
```

---

# Future Improvements

* JWT Authentication
* Employer and Candidate user accounts
* Email notifications
* Saved jobs
* Pagination
* API documentation with Swagger/OpenAPI
* Resume parsing
* Company logos
* Job bookmarking
* Recommendation system
* Docker support
* CI/CD pipeline

---

# License

This project is licensed under the MIT License.

---

# Author

Developed as a backend portfolio project demonstrating RESTful API development using Django and Django REST Framework.
