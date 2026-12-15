students = {}


def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "Needs Improvement"


def add_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        print("Student ID already exists!")
        return

    name = input("Enter student name: ")

    marks = []

    for subject in ["Python", "Math", "Computer Science"]:
        mark = float(input(f"Enter {subject} marks: "))

        if mark < 0 or mark > 100:
            print("Marks must be between 0 and 100.")
            return

        marks.append(mark)

    students[student_id] = {
        "name": name,
        "marks": marks
    }

    print("Student added successfully!")


def display_students():
    if not students:
        print("No student records available.")
        return

    for student_id, details in students.items():
        average = calculate_average(details["marks"])
        grade = calculate_grade(average)

        print("\nStudent ID:", student_id)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("Average:", round(average, 2))
        print("Grade:", grade)


def search_student():
    student_id = input("Enter student ID to search: ")

    student = students.get(student_id)

    if student is None:
        print("Student not found.")
        return

    average = calculate_average(student["marks"])

    print("\nName:", student["name"])
    print("Marks:", student["marks"])
    print("Average:", round(average, 2))
    print("Grade:", calculate_grade(average))


while True:
    print("\n===== STUDENT PERFORMANCE MANAGER =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.")