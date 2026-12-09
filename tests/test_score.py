"""Tests for app.score."""

from app.score import average_score, highest_score, lowest_score, grade_statistics
from app.student import Student

def test_average_score():
    """Test average score works"""
    s1 = Student("Zhang San", "zs@x.com", 91, "W001")
    s2 = Student("Li Si", "ls@x.com", 89, "W002")
    s = [s1, s2]
    average = average_score(s)
    assert average == 90

def test_highest_score():
    """Test highest score works"""
    s1 = Student("Zhang San", "zs@x.com", 91, "W001")
    s2 = Student("Li Si", "ls@x.com", 89, "W002")
    s3 = Student("Zicong Lin", "zl@x.com", 100, "W003")
    s = [s1, s2, s3]
    score, name = highest_score(s)
    assert score == 100
    assert name == "Zicong Lin"

def test_lowest_score():
    """Test lowest score works"""
    s1 = Student("Zhang San", "zs@x.com", 91, "W001")
    s2 = Student("Li Si", "ls@x.com", 89, "W002")
    s3 = Student("Zicong Lin", "zl@x.com", 100, "W003")
    s4 = Student("Sucheng Zhao", "sz@x.com", 1, "W004")
    s = [s1, s2, s3, s4]
    score, name = lowest_score(s)
    assert score == 1
    assert name == "Sucheng Zhao"

def test_grade_statistics():
    """Test grade statistics works"""
    s1 = Student("Zhang San", "zs@x.com", 91, "W001")
    s2 = Student("Li Si", "ls@x.com", 89, "W002")
    s3 = Student("Zicong Lin", "zl@x.com", 100, "W003")
    s4 = Student("Sucheng Zhao", "sz@x.com", 1, "W004")
    s = [s1, s2, s3, s4]
    grade_statistics(s)
    assert grade_statistics(s) == {"A": 2, "B": 1, "C": 0, "D": 0, "F": 1}

if __name__ == "__main__":
    test_average_score()
    test_highest_score()
    test_lowest_score()
    test_grade_statistics()
    print("All tests passed")