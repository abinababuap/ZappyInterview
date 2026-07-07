# Interview Scheduling System - Backend

## Overview

This repository contains the backend implementation of the Interview Scheduling System developed using Django and Django REST Framework.

The backend provides REST APIs for candidate management, interview scheduling, interview status updates, and dashboard statistics.

---

# Technology Stack

- Python
- Django
- Django REST Framework
- SQLite

---

# Features

## Candidate APIs

- Create Candidate
- List Candidates
- Get Candidate Details

## Interview APIs

- Schedule Interview
- List Interviews
- Get Interview Details
- Update Interview Status

## Dashboard API

Returns

- Total Candidates
- Total Interviews
- Completed Interviews
- Cancelled Interviews
- Upcoming Interviews

---

# Business Rules

- Recruiters cannot have overlapping interviews.
- Candidates cannot have overlapping interviews.
- Interview duration must be between 30 minutes and 2 hours.
- Interview status transitions:
  - Scheduled → Completed
  - Scheduled → Cancelled

---

# Setup Instructions

Clone the repository

```bash
git clone <backend-repository-url>
```

Navigate to the project

```bash
cd ZappyInterview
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

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

Start the server

```bash
python manage.py runserver
```

Backend URL

```
http://127.0.0.1:8000/
```

---

# Architecture Decisions

- Django REST Framework ViewSets were used to simplify CRUD API development.
- Business validation is implemented in serializers to keep validation centralized.
- Separate serializer is used for interview status updates.
- Models use ForeignKey relationships to maintain data integrity.
- Dashboard metrics are calculated through ORM aggregation queries.

---

# Assumptions

- Recruiter names uniquely identify recruiters.
- All interview times are in the same timezone.
- Candidate email addresses are unique.
- SQLite is used for local development.

---

# AI Usage Disclosure

### AI Tool Used

- ChatGPT
- Claude

### AI Assisted With

- API boilerplate suggestions
- Debugging support
- README preparation
- Code review and implementation guidance

### Implemented Manually

- Database models
- Business validation logic
- Serializers
- ViewSets
- API endpoints
- Testing and debugging