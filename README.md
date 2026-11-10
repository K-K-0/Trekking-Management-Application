# Trek Management System

A full-stack role-based web application for managing trekking activities. The system allows administrators to manage treks and staff, staff members to manage assigned treks, and users to discover and book trekking events.

## Features

### Authentication
- JWT Authentication
- Role-Based Access Control (Admin, Staff, User)

### Admin
- Manage Treks (Create, Update, Delete)
- Manage Staff and Users
- Assign Staff to Treks
- Dashboard Analytics
- Trek & Booking Statistics
- Search Treks, Users, and Staff

### Staff
- View Assigned Treks
- View Participants
- Update Trek Status
- Update Available Slots

### User
- Browse Available Treks
- Book & Cancel Treks
- View Booking History
- Update Profile
- Export Booking History (CSV)

### Background Tasks
- CSV Export
- Trek Reminder Emails
- Monthly Admin Reports
- Scheduled Tasks using Celery Beat

---

## Tech Stack

### Frontend
- Vue 3
- Vue Router
- Axios
- Bootstrap 5
- Chart.js

### Backend
- Flask
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Flask-Mail

### Database
- SQLite

### Background Processing
- Celery
- Redis

---

## Project Structure

```
backend/
├── models/
├── routes/
├── services/
├── celery_jobs/
├── database.py
└── app.py

frontend/
├── src/
├── components/
├── views/
├── router/
└── api/
```

---

## Database Schema

### User
- id (PK)
- name
- email
- password
- role
- status

### Trek
- id (PK)
- name
- location
- difficulty
- duration
- total_slots
- available_slots
- status
- staff_id (FK → User.id)

### Booking
- id (PK)
- user_id (FK → User.id)
- trek_id (FK → Trek.id)
- status
- created_at

---

## API Overview

### Authentication
- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/auth/me`

### Admin
- Manage Treks
- Manage Staff
- Manage Users
- Dashboard & Statistics
- Search

### User
- Dashboard
- Profile
- Booking & Cancellation
- Booking History
- CSV Export

### Staff
- Assigned Treks
- Participants
- Slot Management
- Trek Status Updates

---

## Installation

### Backend

```bash
# Create virtual environment
python -m venv venv

# Activate environment
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Start Redis
redis-server

# Start Flask
python app.py

# Start Celery Worker
celery -A celery_worker.celery worker --loglevel=info

# Start Celery Beat
celery -A celery_worker.celery beat --loglevel=info
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## Default Admin Account

| Email | Password |
|--------|----------|
| admin@gmail.com | admin |

---

## License

Developed as part of the **Modern Application Development II** course.