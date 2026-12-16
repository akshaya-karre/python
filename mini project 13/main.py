from student_operations import (
    add_student,
    display_students,
    search_student,
    DuplicateStudentError,
    StudentNotFoundError
)


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:

                student_id = input("Enter student ID: ").strip()

                name = input("Enter student name: ").strip()

                marks = float(input("Enter marks: "))

                message = add_student(student_id, name, marks)

                print(message)

            elif choice == 2:

                display_students()

            elif choice == 3:

                student_id = input("Enter student ID: ").strip()

                student = search_student(student_id)

                print("Name:", student["name"])
                print("Marks:", student["marks"])

            elif choice == 4:

                print("Thank you!")
                break

            else:

                print("Please choose a number from 1 to 4.")

        except ValueError as error:

            print("Invalid input:", error)

        except DuplicateStudentError as error:

            print("Error:", error)

        except StudentNotFoundError as error:

            print("Error:", error)

        except KeyboardInterrupt:

            print("\nProgram stopped.")
            break


if __name__ == "__main__":
    main()
