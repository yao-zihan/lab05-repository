"""Tests for app.teacher."""

from app.teacher import Teacher, hashed_password, register, login

def test_hashed_password():
    """Test that hashed_password works."""
    assert hashed_password("1234") != "1234"

def test_teacher():
    """Test that teacher works."""
    t = Teacher("yao", hashed_password("1234"), "class1")
    assert t.username == "yao"
    assert t.table_name == "class1"

def test_teacher_invalid():
    """Test that whether teacher works by Empty Name, Empty Password and Empty table_name inputs."""
    try:
        Teacher("", hashed_password("1234"), "class1")
        assert False, "Empty Name Exception"
    except ValueError:
        pass

    try:
        Teacher("yao", "", "class1")
        assert False, "Password Empty Exception"
    except ValueError:
        pass

    try:
        Teacher("yao", hashed_password("1234"), "")
        assert False, "Empty table_name Exception"
    except ValueError:
        pass

def test_short_password():
    """Test that register works by using short password."""
    teachers = {}
    try:
        register(teachers, "yao", "123", "class1")
        assert False, "Short password."
    except ValueError:
        pass

def test_login():
    """Test that login works."""
    teachers = {}
    register(teachers, "yao", "1234", "class1")
    assert login(teachers, "yao", "1234") == "class1"
    assert login(teachers, "yao", "12345678") is None
    assert login(teachers, "lin", "1234") is None

def test_register_same_username():
    """Test that whether register works by using same username."""
    teachers = {}
    register(teachers, "yao", "1234", "class1")
    try:
        register(teachers, "yao", "12345678", "class2")
        assert False, "Duplicate username."
    except ValueError:
        pass

def test_register_same_table():
    """Test that whether register works by using same table name."""
    teachers = {}
    register(teachers, "yao", "1234", "class1")
    try:
        register(teachers, "lin", "12345678", "class1")
        assert False, "Duplicate table_name."
    except ValueError:
        pass

def test_check_password():
    """Test that check_password works."""
    t = Teacher("yao", hashed_password("1234"), "class1")
    assert t.check_password("1234") is True
    assert t.check_password("12345678") is False

if __name__ == "__main__":
    test_register_same_username()
    test_register_same_table()
    test_check_password()
    test_teacher()
    test_teacher_invalid()
    test_short_password()
    test_login()
    test_hashed_password()
    print("All tests passed!")

