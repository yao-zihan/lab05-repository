"""
This is a file that can store teacher's information like account name and password.
It is using CSV to store teacher's information.
"""

import hashlib

from app.color import (
    colorize,
    RED,
    CYAN,
    GREEN
)

TEACHER_FILE = "data/teachers.csv"
TEACHER_HEADER = "username,password,table_name"

#Using hash to store password. UTF-8 is used to turn input to the same form.
def hashed_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

#Create a teacher class to simplify the code.
class Teacher:
    def __init__(self, username, password, table_name):
        self.username = username
        self.password = password
        self.table_name = table_name

#Set three main information.
    @property
    def username(self):
        return self._username
    @username.setter
    def username(self, value):
        cleaned_username = value.strip()
        if not cleaned_username:
            raise ValueError(colorize("Username is empty!", RED))
        self._username = cleaned_username

    @property
    def password(self):
        return self._password
    @password.setter
    def password(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(colorize("Password cannot be empty!", RED))
        self._password = value.strip()

    @property
    def table_name(self):
        return self._table_name
    @table_name.setter
    def table_name(self, value):
        cleaned_table_name = value.strip()
        if not cleaned_table_name:
            raise ValueError(colorize("Table name cannot be empty!", RED))
        self._table_name = cleaned_table_name


#Turn the class data into CSV information.
    def to_csv(self):
        return f"{self._username},{self._password},{self.table_name}"

#TO check if the input equals the password.
    def check_password(self, password):
        if hashed_password(password) != self._password:
            return False
        return True

def load_teacher():
    """Load all teachers from the CSV file into a dict {username: Teacher}."""
    teachers = {}
    try:
        with open(TEACHER_FILE, "r") as file:  # "r" means read only.
            lines = file.readlines()  # Read the rows at once.
    except FileNotFoundError:
        return teachers
        #read the lines.Return ['W001,Yao,95.0\n', 'W002,Lin,80.0\n'] for example

    for line in lines[1:]:              #Skip the header.
        parts = line.strip().split(",")
        if len(parts) == 3:
            username, password, table_name = parts
            teachers[username] = Teacher(username, password, table_name)
    return teachers

#Save teacher's information into the CSV.
def save_teacher(teachers):
    with open(TEACHER_FILE, "w") as file:
        file.write(TEACHER_HEADER + "\n")       #\n is a must because [1:] will skip all the data.
        for teacher in teachers.values():
            file.write(teacher.to_csv() + "\n")

#To get and validate the user's information.
def register(teachers, username, password, table_name):
    username = username.strip()
    password = password.strip()
    table_name = table_name.strip()
    if len(password) < 4:
        raise ValueError(colorize("Password is too short!", RED))
    if username in teachers:
        raise ValueError(colorize("Username already exists!", RED))
    for teacher in teachers.values():
        if table_name == teacher.table_name:
            raise ValueError(colorize("Table name already exists!", RED))
    teachers[username] = Teacher(username, hashed_password(password), table_name)        #Return the data to the class

#To validate the state of the user.
def login(teachers, username, password):
    username = username.strip()
    password = password.strip()
    teacher = teachers.get(username)
    if teacher is None:
        return None
    if teacher.check_password(password) is True:
        return teacher.table_name
    return None

def print_header(title):
    """Print a header to the screen."""
    print()
    print(colorize("=" * 42, CYAN))
    print(colorize(title, CYAN))
    print(colorize("=" * 42, CYAN))

def print_teacher_menu():
    """TO print a menu for teachers."""
    print_header("Teacher management system")
    print("1.Register new teacher.")
    print("2.Having an account, login.")
    print("3.Exit")

#To run the file.
def do_teacher():
    while True:
        print_teacher_menu()
        teachers = load_teacher()
        choice = input("Please select an option: ").strip()
        if choice == "1":
            username = input("Please enter your username: ")
            password = input("Please enter your password: ")
            table_name = input("Please enter your table name: ")
            try:
                register(teachers, username, password, table_name)
                save_teacher(teachers)
                print(colorize("Registered successfully!", GREEN))
            except ValueError as error:
                print(colorize(f"Register failed: {error}", RED))
        elif choice == "2":
            teachers = load_teacher()
            username = input("Please enter your username: ")
            password = input("Please enter your password: ")
            table_name = login(teachers, username, password)
            if table_name is None:
                print("Login failed.")
            else:
                text = f"Login successfully! Get {table_name}!"
                print(colorize(text, GREEN))
                return table_name
        elif choice == "3":
            return None
        else:
            print("Please enter a valid option.")