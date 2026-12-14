"""
This file is used to define the student data file.
Using “class” to store the basic information about the student, including name,email,id and score.
All by ourselves!
"""

from app.score import (SCORE_MIN, SCORE_MAX, PASS_SCORE, grade_calculation)

from app.color import (
    colorize,
    RED,
    GREEN,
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
        self.name = name
        self.email = email
        self.student_id = student_id
        self.score = score

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        cleaned_name = title_name(value)  #Delete space and title the name
        if not cleaned_name:
            raise ValueError(colorize("Name cannot be empty", RED))
        self._name = cleaned_name

    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, value):
        cleaned_email, message = clean_email(value)
        if cleaned_email is None:
            raise ValueError(message)
        self._email = cleaned_email


    @property
    def student_id(self):
        return self._student_id
    @student_id.setter
    def student_id(self, value):
        cleaned_id = value.strip()
        if not cleaned_id:
            raise ValueError(colorize("Student ID cannot be empty", RED))
        if not cleaned_id.startswith("W"):
            raise ValueError(colorize("Please enter a student ID start with W", RED))
        self._student_id = cleaned_id

    @property
    def score(self):
        return self._score
    @score.setter
    def score(self, value):
        if not isinstance(value, (float, int)):
            raise ValueError(colorize("Score should be a number!", RED))
        if not (Student.MIN_SCORE <= value <= Student.MAX_SCORE):
            raise ValueError(
                colorize(f"Please enter a score between {Student.MIN_SCORE:.0f} and {Student.MAX_SCORE:.0f}!", RED))
        self._score = value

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
        text =  (f"id {self.student_id} | name {self.name} | "
                f"email {self.email} | score {self.score:.1f} | "
                f"status {self.grade()} | {status}")
        return colorize(text, GREEN if self.is_passed() else RED)