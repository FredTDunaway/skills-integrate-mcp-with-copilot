import sys
import unittest
from pathlib import Path

from fastapi import HTTPException

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import app as application


class StudentProfileTests(unittest.TestCase):
    def test_create_and_retrieve_normalized_profile(self):
        profile = application.create_student(
            "  Ada.Student@Mergington.edu ", " Ada  Student ", "11"
        )

        self.assertEqual(profile["email"], "ada.student@mergington.edu")
        self.assertEqual(profile["name"], "Ada Student")
        self.assertEqual(profile["grade"], "11")
        self.assertEqual(
            application.get_student("ADA.STUDENT@MERGINGTON.EDU"),
            profile,
        )

    def test_profile_requires_school_email(self):
        with self.assertRaises(HTTPException) as context:
            application.create_student(
                "student@example.com", "Valid Student", "10"
            )
        self.assertEqual(context.exception.status_code, 400)

    def test_profile_validates_name_and_grade(self):
        with self.assertRaises(HTTPException):
            application.create_student(
                "student@mergington.edu", "1", "10"
            )
        with self.assertRaises(HTTPException):
            application.create_student(
                "student@mergington.edu", "Valid Student", "13"
            )

    def test_seeded_participant_remains_available(self):
        result = application.get_activities()
        profiles = result["Chess Club"]["participant_profiles"]
        self.assertIn(
            "michael@mergington.edu",
            [profile["email"] for profile in profiles],
        )


if __name__ == "__main__":
    unittest.main()
