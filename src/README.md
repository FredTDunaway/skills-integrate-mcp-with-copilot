# Mergington High School Activities API

A super simple FastAPI application that allows students to view and sign up for extracurricular activities.

## Features

- View all available extracurricular activities
- Sign up for activities

## Getting Started

1. Install the dependencies:

   ```
   pip install fastapi uvicorn
   ```

2. Run the application:

   ```
   python app.py
   ```

3. Open your browser and go to:
   - API documentation: http://localhost:8000/docs
   - Alternative documentation: http://localhost:8000/redoc

## API Endpoints

| Method | Endpoint                                                          | Description                                                         |
| ------ | ----------------------------------------------------------------- | ------------------------------------------------------------------- |
| GET    | `/activities`                                                     | Get all activities with their details and current participant count |
| POST   | `/activities/{activity_name}/signup?email=student@mergington.edu` | Sign up for an activity                                             |

## Data Model

The application uses a simple data model with meaningful identifiers:

1. **Activities** - Uses activity name as identifier:

   - Description
   - Schedule
   - Maximum number of participants allowed
   - List of student emails who are signed up

2. **Students** - Uses email as identifier:
   - Name
   - Grade level

All data is stored in memory, which means data will be reset when the server restarts.
# Mergington High School Activities API

The API keeps an email-identified student profile separate from activity
registrations. Profiles store a normalized name, school email, and grade level.
Existing activity participant emails remain supported as profile identifiers.

## Student profile data

- Student names must contain 2-80 characters using letters, spaces, periods,
  apostrophes, or hyphens.
- Grade level must be `9`, `10`, `11`, or `12`.
- Email addresses are trimmed and lowercased and must end in
  `@mergington.edu`.
- `POST /students?email=...&name=...&grade=...` creates or updates a profile.
- `GET /students/{email}` retrieves a profile.
- `GET /activities` includes both the existing `participants` email list and
  `participant_profiles` for teacher-facing member information.

The existing `POST /activities/{activity_name}/signup` and
`DELETE /activities/{activity_name}/unregister` endpoints continue to accept
email identifiers. Signup and profile creation are separate operations, so
existing clients can keep using the original signup workflow.
