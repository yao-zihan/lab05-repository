"""
This is a file that can store teacher's information like account name and password.
It is using CSV to store teacher's information.
"""

import hashlib

from color_function import (
    colorize,
    RED,
    YELLOW
)

TEACHER_FILE = "teachers.csv"
TEACHER_HEADER = "username ,password, table_name"

def password_store(password):
    """It's using hash to store the password.(the idea comes from AI."""
    return hashlib.sha256(password).hexdigest()
#The code is to turn password into hash.

def load_teacher():
    teachers = {}
    with open(TEACHER_FILE, "r") as file:
        lines = file.readlines()        #read the lines.Return ['W001,Yao,95.0\n', 'W002,Lin,80.0\n'] for example
    for line in lines[1:]:              #Skip the header.
        parts = line.strip().split(",")
        if len(parts) == 3:
            username, password, table_name = parts
            teachers[username] = {"password": password, "table": table_name}
    return teachers

def save_teacher(teachers):
    with open(TEACHER_FILE, "w") as file:
        file.write(TEACHER_HEADER + "\n")       #\n is a must because [1:] will skip all the data.
        for username, text in teachers.items():
            file.write(f"{username},{text['password']},{text['table']}\n")

    #This line I use dictionary to store dictionary Yao {password: 123  table: abc}

def register(teachers, username, password, table_name):
    username = username.strip()
    password = password.strip()
    table_name = table_name.strip()
    if not username :
        raise ValueError(colorize("Username is cannot be empty!", RED))
    if len(password) < 4:
        raise ValueError(colorize("Password is too short!", RED))
    if not table_name:
        raise ValueError(colorize("Table name is empty!", RED))