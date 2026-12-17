import csv
import json
import os

CSV_FILE = "dataset.csv"
JSON_FILE = "summary.json"


# Add a dataset record
def add_dataset():

    name = input("Enter dataset name: ").strip()

    if not name:
        print("Dataset name cannot be empty.")
        return

    try:
        score = float(input("Enter quality score (0-100): "))

        if not 0 <= score <= 100:
            print("Score must be between 0 and 100.")
            return

        file_exists = os.path.exists(CSV_FILE)

        with open(CSV_FILE, "a", newline="") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Dataset Name", "Quality Score"])

            writer.writerow([name, score])

        print("Dataset saved successfully!")

    except ValueError:
        print("Please enter a valid number.")


# Display all dataset records
def view_datasets():

    try:
        with open(CSV_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)

            print("\n===== DATASET RECORDS =====")

            found = False

            for row in reader:
                found = True
                print("Name:", row["Dataset Name"])
                print("Score:", row["Quality Score"])
                print("--------------------")

            if not found:
                print("No records found.")

    except FileNotFoundError:
        print("No dataset file exists yet.")


# Calculate average score and save JSON summary
def create_summary():

    try:
        with open(CSV_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)
            scores = []

            for row in reader:
                scores.append(float(row["Quality Score"]))

        if not scores:
            print("No dataset scores available.")
            return

        average = sum(scores) / len(scores)

        summary = {
            "total_datasets": len(scores),
            "average_quality_score": round(average, 2)
        }

        with open(JSON_FILE, "w") as file:
            json.dump(summary, file, indent=4)

        print("Summary saved successfully!")
        print("Average score:", round(average, 2))

    except FileNotFoundError:
        print("Add a dataset before creating a summary.")

    except (ValueError, KeyError):
        print("The CSV file contains invalid data.")


# Main menu
def main():

    while True:

        print("\n===== AI DATASET MANAGER =====")
        print("1. Add Dataset")
        print("2. View Datasets")
        print("3. Create Summary")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_dataset()

        elif choice == "2":
            view_datasets()

        elif choice == "3":
            create_summary()

        elif choice == "4":
            print("Program closed.")
            break

        else:
            print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()