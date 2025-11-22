# Clinic Management

A Django project for managing a clinic: patients, doctors, appointments, and prescriptions.

## Technology Used
- Python 3.13
- Django 5
- Django REST Framework
- SQLite / PostgreSQL (optional)

## Features
- CRUD for Patients
- CRUD for Doctors
- CRUD for Appointments with working-hours and overlapping validation
- CRUD for Prescriptions (only for completed appointments)
- Token-based authentication (optional)

## Local Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd clinic-management

# Create and activate virtual environment
python -m venv veenv
# Linux / Mac
source veenv/bin/activate
# Windows
veenv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser

# Run server
python manage.py runserver
```

## API Endpoints

```text
/api/patients/       - Patients CRUD
/api/doctors/        - Doctors CRUD
/api/appointments/   - Appointments CRUD
/api/prescriptions/  - Prescriptions CRUD
```
