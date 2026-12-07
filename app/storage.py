"""
This file is used to define the method of CSV.
The CSV method is the advice of AI.
"""

from app.score import SCORE_MIN, SCORE_MAX
from app.student import Student

CSV_HEADER = "student_id,name,email,score"


def student_from_csv(line):
    """
    Parse a single line of CSV string into a Student object (using split).
    Return None on failure.
    """
    parts = line.strip().split(",")
    if len(parts) != 4:
        return None
    student_id, name, email, score_text = parts

    try:
        score = float(score_text)
    except ValueError:
        return None

    if not (SCORE_MIN <= score <= SCORE_MAX):
        return None

    try:
        return Student(name, email, score, student_id)
    except ValueError:
        return None


def student_to_csv(student):
    """Turn students into csv string"""
    return ",".join(
        [student.student_id, student.name, student.email, str(student.score)])