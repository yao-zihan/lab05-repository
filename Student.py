"""
This file is used to define the student data file.
Using “class” to store the basic information about the student, including name,email,id and score.
All by ourselves!
"""

from Score import (SCORE_MIN, SCORE_MAX, PASS_SCORE, grade_calculation)

from color_function import (
    colorize,
    RED,
    YELLOW
)

def title_name(name):
    """Clean and format a student's name."""
    return " ".join(name.strip().split()).title()  # Using a " " to split the names.


def clean_email(email):
    """Clean and format a student's email."""
    cleaned_email = email.strip().lower()
    if "@" not in cleaned_email:
        return None, colorize("Missing @ symbol", YELLOW)
    if "." not in cleaned_email:
        return None, colorize("Missing a DOT", YELLOW)
    return cleaned_email, "Valid"


class Student:
    """This class is used to define the student data file"""
    MIN_SCORE = SCORE_MIN
    MAX_SCORE = SCORE_MAX

    def __init__(self, name, email, score, student_id):
        cleaned_name = title_name(name)

        cleaned_email, message= clean_email(email)

        cleaned_id = student_id.strip()
        if not cleaned_name:  # Empty name check.
            raise ValueError(colorize("Name cannot be empty", RED))

        if cleaned_email is None:  # Empty email check.
            raise ValueError(message)

        if not cleaned_id:      # Empty id check.
            raise ValueError(colorize("Please enter a valid student ID", RED))

        if not cleaned_id.startswith("W"):
            raise ValueError(colorize("Please enter a student ID start with W", RED))

        if not (Student.MIN_SCORE <= score <= Student.MAX_SCORE):
            raise ValueError(
                colorize(f"Please enter a score between {Student.MIN_SCORE:.0f} and {Student.MAX_SCORE:.0f}", RED))

        self._name = cleaned_name
        self._email = cleaned_email
        self.student_id = cleaned_id
        self.score = score

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    def is_passed(self):
        """return true if student passed the exam."""
        return self.score >= PASS_SCORE

    def grade(self):
        """return the grade of the student."""
        return grade_calculation(self.score)

    def __str__(self):
        if self.is_passed():
            status = "PASS"
        else:
            status = "FAIL"
        return (f"id {self.student_id} | name {self.name} | "
                f"email {self.email} | score {self.score:.1f} | "
                f"status {self.grade()} | {status}")
