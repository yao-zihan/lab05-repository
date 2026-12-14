"""This file is the driver of the system."""

from app.color import(
    colorize,
    GREEN,
    RED,
    CYAN,
    YELLOW
)
from app.student import Student, title_name
from app.storage import student_from_csv , student_to_csv , CSV_HEADER
from app.score import PASS_SCORE
from app.score import highest_score , lowest_score , average_score , grade_statistics
from app.teacher import do_teacher
import copy

def print_header(title):
    """Print a header to the screen."""
    print()
    print(colorize("=" * 42, CYAN))
    print(colorize(title, CYAN))
    print(colorize("=" * 42, CYAN))

def print_menu():
    """display the menu options"""
    print_header("Students' scores management system")
    print(" 1. Display all students")
    print(" 2. Add new student")
    print(" 3. Edit student")
    print(" 4. Delete student")
    print(" 5. Search student according to ID")
    print(" 6. Search (Name / ID / Email)")
    print(" 7. Filter student")
    print(" 8. Show statistics")
    print(" 9. Save statistics")
    print(" u. Undo Add / Edit / Delete operation")
    print(" 0. Exit program")

#------------------------------choice 1-------------------------------
def display_all_students(students):
    """Display all students"""
    if not students:
        print(colorize("The student list is empty.", YELLOW))
        return

    print("=" * 37, "Student List", "=" * 37)
    print(f"ID                |Name                |Email                    |Score    |Grade    |Passing or not")
    print("-" * 88)
    for student in students:
        print(f"{student.student_id: <18}|{student.name: <20}|{student.email: <25}|{student.score: <9}|{student.grade():<9}|{student.is_passed()}")
    print("-" * 88)
    print(f"Number of students: {len(students)}")
    print(f"Average Score: {average_score(students)}")
    print(f"Grade Statistics: {grade_statistics(students)}")
    print(f"Highest Score: {highest_score(students)}")
    print(f"Lowest Score: {lowest_score(students)}")
    passing = 0
    for student in students:
        if student.score >= 60.0:
            passing += 1
    print(f"Passing rate: {passing / len(students)*100}%")

def score_rank(students):
    """Show every student's name and score"""
    print_header("Score rank")
    if not students:
        print(colorize("The student list is empty.", CYAN))
        return

    # Copy the list.
    ranked = []
    for student in students:
        ranked.append(student)

    n = len(ranked)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if ranked[j].score < ranked[j + 1].score:
                temp = ranked[j]
                ranked[j] = ranked[j + 1]
                ranked[j + 1] = temp

    # Print the name and the score.
    position = 1
    for student in ranked:
        hearts = "❤" * int(student.score / 10)
        print(f"{position:<2}. {student.name:<6} score: {student.score:<6.1f} {hearts}")
        position += 1
#------------------------------choice 2-------------------------------
def add_new_student(students):
    """Add a new student to the student list."""
    while True:
        while True:
            name = get_nonempty("Student Name is:")    # Add the name
            if name.isdigit():
                print(colorize("Name can't be just numbers.", YELLOW))
            else:
                break

        while True:
            cleaned_email = get_nonempty("Student Email is:")    # Add the email with the true form
            if "@" not in cleaned_email and "." in cleaned_email:
                print(colorize("Missing @ symbol",YELLOW))
            elif "." not in cleaned_email and "@" in cleaned_email:
                print(colorize("Missing a DOT",YELLOW))
            elif "@" not in cleaned_email and "." not in cleaned_email:
                print(colorize("Missing a DOT and @ symbol",YELLOW))
            else:
                cleaned_email = cleaned_email.strip().lower()
                break
        email = cleaned_email
        while True:                                  # Add the score
            try:
                score_in = float(get_nonempty("Student Score is:"))
                if score_in > 100.0 or score_in < 0.0:
                    print(colorize("Please enter a score between 0 and 100", RED))
                else:
                    break
            except ValueError:
                print(colorize("Invalid input of score", YELLOW))
        score = score_in
        while True:                           # Add the Student ID
            cleaned_id = get_nonempty("Student ID is:")
            repeated_name = False
            for student in students:
                if student.student_id == cleaned_id:
                    repeated_name = True
                    break
            if repeated_name:
                print(colorize(f"The student id already exists", YELLOW))
            elif not cleaned_id.startswith("W"):
                print(colorize("Please enter a student ID start with W", YELLOW))
            else:
                student_id = cleaned_id
                student_id = student_id.strip()
                break

        try:
            new_student = Student(name, email, score, student_id)     # Add into the student list
            students.append(new_student)
            print(colorize(f"Successfully added new student:{new_student}", GREEN))
            break
        except ValueError:
            print(colorize("Invalid input", RED))

# -----------------------------choice 3-------------------------------
def edit_student(students):
    """Edit a student from student list"""
    while True:
        target_student = get_nonempty("Input the id of the student you want to edit:")
        found_student = None
        for s in students:
            if s.student_id == target_student:         # Choose the student whose information need to edit
                found_student = s
                break

        if  found_student is not None:
            print(colorize(f"Successfully selected the student:{found_student.name} {found_student.student_id}", GREEN))
            break
        else:
            print(colorize("Student not found", YELLOW))
    while True:
        print("Which information of the student you want to change?")
        print("1. name")
        print("2. email")
        print("3. score")                              # Choose which information to edit
        print("4. student id")
        print("5. Exit")
        number = get_nonempty("Please enter your choice: ")
        if number == "1":
            while True:         # Change the name
                name_change = title_name(get_nonempty("Please enter the name of the student: "))
                if name_change.isdigit():
                    print(colorize("Name can't be numbers.", YELLOW))
                else:
                    found_student._name = name_change
                    break
                print(colorize(f"Successfully changed the name of the student: {name_change}", GREEN))

        if number == "2":         # Change the email
            while True:
                email_change = get_nonempty("Student Email is:")
                if "@" not in email_change and "." in email_change:
                    print(colorize("Missing @ symbol", YELLOW))
                elif "." not in email_change and "@" in email_change:
                    print(colorize("Missing a DOT", YELLOW))
                elif "@" and "." not in email_change:
                    print(colorize("Missing a DOT and @ symbol", YELLOW))
                else:
                    email_change = email_change.strip().lower()
                    break
            found_student._email = email_change
            print(colorize(f"Successfully changed the email is:{email_change}", GREEN))

        if number == "3":         # Change the score
            while True:
                try:
                    score_change = float(get_nonempty("Student Score is:"))
                    if score_change >= 100.0 or score_change <= 0.0:
                        print(colorize("Please enter a score between 0 and 100", RED))
                    else:
                        break
                except ValueError:
                    print(colorize("Invalid input of score", YELLOW))
            found_student.score = score_change
            print(colorize(f"Successfully changed the score is:{score_change}", GREEN))

        if number == "4":         # Change the student id
            while True:
                id_change = get_nonempty("Student ID is:")
                repeated_name = False
                for student in students:
                    if student.student_id == id_change:
                        repeated_name = True
                        break
                if repeated_name:
                    print(colorize(f"The student id already exists", YELLOW))
                if not id_change.startswith("W"):
                    print(colorize("Please enter a student ID start with W", YELLOW))
                else:
                    id_change = id_change.strip()
                    break
            found_student.student_id = id_change
            print(colorize(f"Successfully changed the student ID is:{id_change}", GREEN))
        if number == "5":         # Conclude and exit
            print("Exit editing!")
            break


# -----------------------------choice 4-------------------------------
def delete_student(students):
    """Delete student from students list"""
    print_header("Delete Student")
    student_id = get_nonempty("Student ID of the student to delete:")
    student = search_by_id(students, student_id)
    if student is None:
        print(colorize(f"No student found with {student_id} 。", RED))
        return
    students.remove(student)
    print(colorize(f"Successfully delete {student.name}。", GREEN))


def get_nonempty(prompt):
    """Check whether the input is empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(colorize("Input cannot be empty. Please try again.", YELLOW))

#-----------------------------choice 5-------------------------------
def search_by_id(students, written_id):
    """Search student by ID"""
    for student in students:
        if student.student_id == written_id:
            return student
    return None

#-----------------------------choice 6-------------------------------
def search_students(students, query):
    """Search by name/student ID/email. Return a list of matches."""
    query = query.strip().lower()
    matches = []
    for student in students:
        if (query in student.name.lower()
                or query in student.student_id.lower()
                or query in student.email.lower()):
            matches.append(student)
    return matches

#-----------------------------choice 7-------------------------------
def filter_by_grade(students, letter):
    #Return student by grade.
    return [student for student in students if student.grade() == letter]

def filter_by_pass(students, passed):
    # Return student by passed or not.
    return [student for student in students if student.is_passed() == passed]

def filter_student(students):
    # Mix the two functions above.
    print_header("Filter student")
    if not students:
        print("No students")
        return
    print("1.Filter by grade A/B/C/D/F")
    print("2.Filter by PASS or not")
    print("0.Return")
    choice = input("please enter your choice: ")
    if choice == "1":                              #Filter by grade.
        letter = input("please enter A/B/C/D/F: ")
        if letter not in ("A","B","C","D","F"):
            print(colorize("please enter correct letter",RED))
            return
        result = filter_by_grade(students, letter)

    elif choice == "2":                            #Filter by passed or not.
        answer = input("please enter P or F: ")
        if answer not in ("P","F"):
            print(colorize("please enter correct answer",RED))
            return
        result = filter_by_pass(students, answer == "P")

    elif choice == "0":                            #Exit
        return

    else:
        print(colorize("Incorrect choice", RED))
        return

    if not result:
        print("There are no students in that condition")
        return
    for student in result:
        print(student)

#-----------------------------------choice 8-----------------------------------------

def show_statistics(students):
    #Show the statistics of students.
    print_header("Show statistics")
    if not students:
        print("No students")
        return
    passed = 0
    for student in students:
        if student.score >= PASS_SCORE:
            passed += 1
    pass_rate = passed / len(students)
    highest , best = highest_score(students)
    lowest , worst = lowest_score(students)
    average = average_score(students)
    status = grade_statistics(students)

    print(f"Number of students: {len(students)}")
    print(f"Best: {colorize(str(best), GREEN)} {highest}")      #Using color to differentiate best and worst.
    print(f"Worst: {colorize(str(worst), RED)} {lowest}")
    print(f"Average score: {average}")
    print(f"A:{status["A"]}")
    print(f"B:{status["B"]}")
    print(f"C:{status["C"]}")
    print(f"D:{status["D"]}")
    print(f"F:{status["F"]}")
    print(f"pass rate: {pass_rate:.1%}")

#-----------------------------------choice 9-----------------------------------------
"""!!!These are generated by AI!!!"""
def load_students(filename):
    """From a CSV file, return a list of students"""
    students = []                          #Prepare an empty array to store information.
    try:
        with open(filename, "r") as file:  #"r" means read only.
            lines = file.readlines()       #Read the rows at once.
    except FileNotFoundError:
        return students

    for line in lines[1:]:                  # Skip the header of the CSV.
        student = student_from_csv(line)
        if student is not None:
            students.append(student)
    return students


def save_students(students, filename):
    """Save the list of students"""
    try:
        with open(filename, "w") as file:   #"w" means writing mode.
            file.write(CSV_HEADER + "\n")
            for student in students:
                file.write(student_to_csv(student) + "\n")   #Turn every student into CSV.
        return True
    except OSError as error:
        print(colorize(f"Save error {error}", RED))
        return False
#-----------------------------------MAIN-----------------------------------------
def students_file(table_name):
    """This inspiration comes from AI, because there's a rule for the title: no space."""
    safe = ""
    for c in table_name:
        if c.isalnum() or c in "_-":        #That's a rule for the CSV file.
            safe += c
    if not safe:
        safe = "class"                      #Set a static name if the name before is not safe.
    return f"data/students_{safe}.csv"

def student_main(table_name):
    """A merge of the functions above, acting as the main function."""
    filename = students_file(table_name)
    students = load_students(filename)
    undo_stack = []

    while True:
        print_menu()
        choice = input("Please select an option: ").strip()

        if choice in ("2", "3", "4"):
            undo_stack.append(copy.deepcopy(students))
            if len(undo_stack) > 10:
                undo_stack.pop(0)

        if choice == "1":
            display_all_students(students)
            score_rank(students)
        elif choice == "2":
            add_new_student(students)
        elif choice == "3":
            edit_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            student_id = input("Student ID: ").strip()
            student = search_by_id(students, student_id)
            if student is None:
                print(colorize("No student found.", YELLOW))
            else:
                print(student)
        elif choice == "6":
            query = input("Keyword (name / ID / email): ").strip()
            matches = search_students(students, query)
            if not matches:
                print(colorize("No matches.", YELLOW))
            else:
                for student in matches:
                    print(student)
        elif choice == "7":
            filter_student(students)
        elif choice == "8":
            show_statistics(students)
        elif choice == "9":
            if save_students(students, filename):
                print(colorize("Saved.", GREEN))
        elif choice == "0":
            save_students(students, filename)
            print("Goodbye.")
            break
        elif choice == "u":
            if undo_stack:
                students[:] = undo_stack.pop()
                print(colorize("Undo done.", GREEN))
            else:
                print(colorize("Nothing to undo.", YELLOW))
        else:
            print(colorize("Invalid option.", RED))

def main():
    """Main function"""
    table_name = do_teacher()
    if table_name is None:
        print("Goodbye.")
        return
    text = f"Welcome! Entering table: {table_name}"
    print(colorize(text, GREEN))
    student_main(table_name)
