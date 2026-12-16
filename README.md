# lab05-repository of Group 3
## Student Score Management System

A console application for managing students' scores and grades, built with Python.
Teachers can register, log in, and manage the students in their own class.

### Team Members

- Yao Zihan
- Lin Zicong
- Tang Minze

### Features

- Teacher registration and login (passwords stored as SHA-256 hashes)
- Each teacher manages their own class (one CSV file per class)
- Add / edit / delete students
- Search students by name / id(starts with W) / email
- Filter students by grade (A-F) or by pass/fail
- Show statistics: average, highest, lowest, pass rate, grade distribution
- Save and load data from CSV files
- Unit tests for `student.py` , `score.py` and `teacher.py`

### Project Structure

| File | Description                                                 |
|---|-------------------------------------------------------------|
| `run.py` | Entry point: imports `main()` from `app.menu` and runs it   |
| `app/color.py` | ANSI colour helpers (`colorize`)                            |
| `app/score.py` | Grade calculation, average, highest/lowest, grade statistics |
| `app/student.py` | `Student` class with validation on name, email, ID and score |
| `app/teacher.py` | `Teacher` class, hashed password, register/login     |
| `app/storage.py` | Convert between CSV lines and `Student` objects             |
| `app/menu.py` | Menus, CRUD, search, filter, statistics, save/load, `main()` |
| `tests/test_student.py` | Unit tests for `Student`                                    |
| `tests/test_score.py` | Unit tests for `Score` functions                            |
| `tests/test_teacher.py` | Unit tests for `Teacher`                  |

### Contributions
#### Zihan Yao
- Build teacher registration and login (`app/teacher.py`).
- Connected the teacher menu to the student menu (`main`, `do_teacher`).
- Created the `Student` class with validation (`app/student.py`).
- Wrote the choice 7-9 (`app/menu.py`).
- Create grade calculation and statistics (`app/score.py`).
- Wrote the unit test of Student (`tests/test_student.py`).

#### Zicong Lin
- Implemented CSV persistence (`app/storage.py`).
- Wrote unit tests for Score. (`tests/test_score.py`)
- Wrote the choice 4-6 (`app/menu.py`).
- Create the method of undo the choice.

#### Mingze Tang
- Added terminal colors and input helpers (`app/color.py`). 
- Wrote the unit test of Teacher (`tests/test_teacher.py`)
- Wrote the choice 1-3 (`app/menu.py`).

### Some Thoughts

First of all, as the leader of the project, I would like to thank our teacher Mr Drohan, Dave and Miss Wang.
Then, I really appreciate my classmate Sucheng Zhao for giving me the advice on teacher's register and login system.
Also, I would like to thank my two group members, Zicong Lin and Mingze Tang, for their contributions.
Back to our project that lasts a month, I really learnt a lot, not only about the syntax rules of python, but the method of AI learning.
I will never forget that night I came up with an idea on registering.
I am happy that I have learnt so much from coding.