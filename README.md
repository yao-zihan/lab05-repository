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
- Unit tests for `Student.py` and `Score.py`

### Project Structure

| File | Description                                                  |
|---|--------------------------------------------------------------|
| `Driver.py` | Main entry point: from teacher login to student menu         |
| `teacher.py` | Teacher account manager (register / login, password hashing) |
| `Student.py` | Student class with data validation                           |
| `Score.py` | Grade calculation and statistics                             |
| `student_information_table.py` | Student CSV read/write helpers                               |
| `color_function.py` | Terminal colour adder                                        |
| `test_student.py` | Unit tests for the Student class                             |
| `test_score.py` | Unit tests for the Score functions                           |

### Some Thoughts

First of all, as the leader of the project, I would like to thank our teacher Mr Drohan, Dave and Miss Wang.
Then, I really appreciate my classmate Sucheng Zhao for giving me the advice on teacher's register and login system.
Also, I would like to thank my two group members, Zicong Lin and Mingze Tang, for their contributions.
Back to our project that lasts a month, I really learnt a lot, not only about the syntax rules of python, but the method of AI learning.
I will never forget that night I came up with an idea on registering.
I am happy that I have learnt so much from coding.