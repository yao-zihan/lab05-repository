"""
This file is used to define the score statistics.
Including the method of grade calculation and average score.
"""

SCORE_MIN = 0
SCORE_MAX = 100
PASS_SCORE = 60.0

def grade_calculation(score):
    """Calculate a grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def average_score(students):
    """Calculate a average score."""
    if not students:
        return None
    total_score = 0
    for student in students:
        total_score += student.score
    average = total_score / len(students)
    return  average

def highest_score(students):
    """Calculate a highest score."""
    if not students:
        return None
    highest = students[0].score
    best = students[0].name
    for student in students:

        if student.score > highest :
            highest = student.score
            best = student.name
    return highest,best

def lowest_score(students):
    """Calculate a lowest score."""
    if not students:
        return None
    lowest = students[0].score
    worst = students[0],name
    for student in students:

        if student.score < lowest :
            lowest = student.score
            worst = student.name
    return lowest,worst

def grade_statistics(students):
    """Count the number of students in each grade."""
    count_a = 0
    count_b = 0
    count_c = 0
    count_d = 0
    count_f = 0
    for student in students:
        grade = grade_calculation(student.score)
        if grade == "A":
            count_a += 1
        elif grade == "B":
            count_b += 1
        elif grade == "C":
            count_c += 1
        elif grade == "D":
            count_d += 1
        else:
            count_f += 1
    return {"A": count_a, "B": count_b, "C": count_c, "D": count_d, "F": count_f}
