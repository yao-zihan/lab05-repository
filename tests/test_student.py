"""Tests for app.student."""

from app.student import Student, title_name, clean_email

"""Test strip"""
def test_title_name():
    assert title_name("  Zihan Yao  ") == "Zihan Yao"

"""Test strip"""
def test_clean_email():
    assert clean_email("  ZY@X.COM ") == ("zy@x.com", "Valid")

"""Test score validation"""
def test_student_creation_first():
    s = Student("Zihan Yao", "zy@x.com", 91, "W001")
    assert s.name == "Zihan Yao"
    assert s.email == "zy@x.com"
    assert s.score == 91
    assert s.student_id == "W001"
    assert s.is_passed() is True
    assert s.grade() == "A"

def test_student_creation_second():
    s = Student("Zicong Lin", "zl@x.com", 86, "W002")
    assert s.name == "Zicong Lin"
    assert s.email == "zl@x.com"
    assert s.score == 86
    assert s.student_id == "W002"
    assert s.is_passed() is True
    assert s.grade() == "B"

def test_student_creation_third():
    s = Student("Mingze Tang", "mt@x.com", 78, "W003")
    assert s.name == "Mingze Tang"
    assert s.email == "mt@x.com"
    assert s.score == 78
    assert s.student_id == "W003"
    assert s.is_passed() is True
    assert s.grade() == "C"

def test_student_creation_forth():
    s = Student("Sucheng Zhao", "sz@x.com", 66, "W004")
    assert s.name == "Sucheng Zhao"
    assert s.email == "sz@x.com"
    assert s.score == 66
    assert s.student_id == "W004"
    assert s.is_passed() is True
    assert s.grade() == "D"

def test_student_creation_fifth():
    s = Student("Jinsheng Wang", "jw@x.com", 50, "W005")
    assert s.name == "Jinsheng Wang"
    assert s.email == "jw@x.com"
    assert s.score == 50
    assert s.student_id == "W005"
    assert s.is_passed() is False
    assert s.grade() == "F"

"""Test invalid score, id, email and empty name."""
def test_student_invalid():
    try:
        Student("", "zs@x.com", 90, "W001")
        assert False, "Empty Name Exception"
    except ValueError:
        pass

    try:
        Student("Zhang San", "zs1xcom", 90, "W001")
        assert False, "Wrong Email Exception"
    except ValueError:
        pass

    try:
        Student("Zhang San", "zs@x.com", 150, "W001")
        assert False, "Invalid Score Exception"
    except ValueError:
        pass

    try:
        Student("Zhang San", "zs@x.com", 90, "A001")
        assert False, "Id should start with W"
    except ValueError:
        pass


if __name__ == "__main__":
    test_title_name()
    test_clean_email()
    test_student_creation_first()
    test_student_creation_second()
    test_student_creation_third()
    test_student_creation_forth()
    test_student_creation_fifth()
    test_student_invalid()
    print("All tests passed")