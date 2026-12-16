print("student record management system")
class DuplicateStudentError(Exception):
    pass


class StudentNotFoundError(Exception):
    pass


students = {}


def add_student(student_id, name, marks):

    if student_id in students:
        raise DuplicateStudentError("Student ID already exists.")

    if not name.strip():
        raise ValueError("Student name cannot be empty.")

    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    students[student_id] = {
        "name": name,
        "marks": marks
    }

    return "Student added successfully!"


def display_students():

    if not students:
        print("No student records found.")
        return

    print("\n===== STUDENT RECORDS =====")

    for student_id, details in students.items():

        print("ID:", student_id)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("---------------------")


def search_student(student_id):

    if student_id not in students:
        raise StudentNotFoundError("Student not found.")

    return students[student_id]