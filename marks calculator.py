# Student Marks Calculator - Version 2

print("===== STUDENT MARKS CALCULATOR =====")

# Get student details
name = input("Enter student name: ")
roll_number = input("Enter roll number: ")
age = int(input("Enter age: "))

# Get subject marks
python_marks = float(input("Enter Python marks: "))
maths_marks = float(input("Enter Maths marks: "))
computer_marks = float(input("Enter Computer marks: "))

# Calculate total and average
total_marks = python_marks + maths_marks + computer_marks
average_marks = total_marks / 3

# Display results
print("\n===== STUDENT REPORT =====")

print(f"Student Name: {name}")
print(f"Roll Number: {roll_number}")
print(f"Age: {age}")

print("--------------------------")

print(f"Python Marks: {python_marks}")
print(f"Maths Marks: {maths_marks}")
print(f"Computer Marks: {computer_marks}")

print("--------------------------")

print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks}")

print("==========================")