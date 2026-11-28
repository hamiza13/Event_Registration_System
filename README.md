
# Event Registration System

A backend project developed using Django and SQLite as part of the CodeAlpha Backend Development Internship.

## Features
- Create and manage events
- View all events
- View event details
- Register for events
- Prevent duplicate registrations
- Check event seat availability
- View event registrations
- Cancel registrations
- Django Admin Panel

## Technologies Used
- Python
- Django
- SQLite
- Postman

## Setup Instructions

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Run migrations:

   python manage.py migrate

5. Start the server:

   python manage.py runserver

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/events/ | List events |
| POST | /api/events/create/ | Create event |
| GET | /api/events/1/ | Event details |
| POST | /api/events/1/register/ | Register |
| GET | /api/events/1/registrations/ | View registrations |
| DELETE | /api/registrations/1/cancel/ | Cancel registration |
