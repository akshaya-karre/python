def get_student_name():
    name = input("Enter student name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter student name: ").strip()

    return name


def get_marks():
    marks = []

    subjects = ["Python", "Mathematics", "Computer Science"]

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks: "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    return marks


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    return calculate_total(marks) / len(marks)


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


def display_report(name, marks):
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)

    print("\n===== STUDENT REPORT =====")
    print("Student Name:", name)
    print("Python Marks:", marks[0])
    print("Mathematics Marks:", marks[1])
    print("Computer Science Marks:", marks[2])
    print("Total Marks:", total)
    print("Average:", round(average, 2))
    print("Grade:", grade)
    print("==========================")


def main():
    print("STUDENT GRADE CALCULATOR")

    name = get_student_name()
    marks = get_marks()

    display_report(name, marks)


main()