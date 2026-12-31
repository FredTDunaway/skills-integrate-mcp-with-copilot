"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path
import re

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

SCHOOL_EMAIL_DOMAIN = "mergington.edu"
NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z .'-]{1,79}$")
VALID_GRADES = {"9", "10", "11", "12"}

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Soccer Team": {
        "description": "Join the school soccer team and compete in matches",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "participants": ["liam@mergington.edu", "noah@mergington.edu"]
    },
    "Basketball Team": {
        "description": "Practice and play basketball with the school team",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["ava@mergington.edu", "mia@mergington.edu"]
    },
    "Art Club": {
        "description": "Explore your creativity through painting and drawing",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["amelia@mergington.edu", "harper@mergington.edu"]
    },
    "Drama Club": {
        "description": "Act, direct, and produce plays and performances",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 20,
        "participants": ["ella@mergington.edu", "scarlett@mergington.edu"]
    },
    "Math Club": {
        "description": "Solve challenging problems and participate in math competitions",
        "schedule": "Tuesdays, 3:30 PM - 4:30 PM",
        "max_participants": 10,
        "participants": ["james@mergington.edu", "benjamin@mergington.edu"]
    },
    "Debate Team": {
        "description": "Develop public speaking and argumentation skills",
        "schedule": "Fridays, 4:00 PM - 5:30 PM",
        "max_participants": 12,
        "participants": ["charlotte@mergington.edu", "henry@mergington.edu"]
    }
}


def normalize_email(email: str) -> str:
    """Normalize and validate a Mergington school email address."""
    normalized = email.strip().lower()
    if (
        " " in normalized
        or "@" not in normalized
        or normalized.rsplit("@", 1)[1] != SCHOOL_EMAIL_DOMAIN
    ):
        raise HTTPException(
            status_code=400,
            detail=f"Email must be a valid @{SCHOOL_EMAIL_DOMAIN} school address",
        )
    return normalized


def validate_name(name: str) -> str:
    normalized = " ".join(name.split())
    if not NAME_PATTERN.fullmatch(normalized):
        raise HTTPException(
            status_code=400,
            detail="Name must be 2-80 characters and contain only letters, spaces, periods, apostrophes, or hyphen",
        )
    return normalized


def validate_grade(grade: str) -> str:
    normalized = str(grade).strip()
    if normalized not in VALID_GRADES:
        raise HTTPException(
            status_code=400,
            detail="Grade must be one of 9, 10, 11, or 12",
        )
    return normalized


# Seed profiles for participants that already exist in the activity database.
student_profiles = {
    "michael@mergington.edu": {"name": "Michael", "email": "michael@mergington.edu", "grade": "9"},
    "daniel@mergington.edu": {"name": "Daniel", "email": "daniel@mergington.edu", "grade": "9"},
    "emma@mergington.edu": {"name": "Emma", "email": "emma@mergington.edu", "grade": "10"},
    "sophia@mergington.edu": {"name": "Sophia", "email": "sophia@mergington.edu", "grade": "10"},
    "john@mergington.edu": {"name": "John", "email": "john@mergington.edu", "grade": "11"},
    "olivia@mergington.edu": {"name": "Olivia", "email": "olivia@mergington.edu", "grade": "11"},
    "liam@mergington.edu": {"name": "Liam", "email": "liam@mergington.edu", "grade": "9"},
    "noah@mergington.edu": {"name": "Noah", "email": "noah@mergington.edu", "grade": "9"},
    "ava@mergington.edu": {"name": "Ava", "email": "ava@mergington.edu", "grade": "10"},
    "mia@mergington.edu": {"name": "Mia", "email": "mia@mergington.edu", "grade": "10"},
    "amelia@mergington.edu": {"name": "Amelia", "email": "amelia@mergington.edu", "grade": "11"},
    "harper@mergington.edu": {"name": "Harper", "email": "harper@mergington.edu", "grade": "11"},
    "ella@mergington.edu": {"name": "Ella", "email": "ella@mergington.edu", "grade": "12"},
    "scarlett@mergington.edu": {"name": "Scarlett", "email": "scarlett@mergington.edu", "grade": "12"},
    "james@mergington.edu": {"name": "James", "email": "james@mergington.edu", "grade": "11"},
    "benjamin@mergington.edu": {"name": "Benjamin", "email": "benjamin@mergington.edu", "grade": "11"},
    "charlotte@mergington.edu": {"name": "Charlotte", "email": "charlotte@mergington.edu", "grade": "12"},
    "henry@mergington.edu": {"name": "Henry", "email": "henry@mergington.edu", "grade": "12"},
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    response = {}
    for activity_name, activity in activities.items():
        response[activity_name] = {
            **activity,
            "participant_profiles": [
                student_profiles.get(
                    email,
                    {
                        "name": email.split("@", 1)[0].replace(".", " ").title(),
                        "email": email,
                        "grade": "Unassigned",
                    },
                )
                for email in activity["participants"]
            ],
        }
    return response


@app.post("/students")
def create_student(email: str, name: str, grade: str):
    """Create or update a student profile using the school email."""
    normalized_email = normalize_email(email)
    normalized_name = validate_name(name)
    normalized_grade = validate_grade(grade)
    profile = {
        "name": normalized_name,
        "email": normalized_email,
        "grade": normalized_grade,
    }
    student_profiles[normalized_email] = profile
    return profile


@app.get("/students/{email}")
def get_student(email: str):
    """Retrieve a student profile by email identifier."""
    normalized_email = normalize_email(email)
    if normalized_email not in student_profiles:
        raise HTTPException(status_code=404, detail="Student profile not found")
    return student_profiles[normalized_email]


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]
    email = normalize_email(email)

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is already signed up"
        )

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(activity_name: str, email: str):
    """Unregister a student from an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]
    email = normalize_email(email)

    # Validate student is signed up
    if email not in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is not signed up for this activity"
        )

    # Remove student
    activity["participants"].remove(email)
    return {"message": f"Unregistered {email} from {activity_name}"}
