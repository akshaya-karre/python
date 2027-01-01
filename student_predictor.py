import os
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# Find CSV file in the same folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "student_data.csv")


def train_model():

    print("\nLoading student dataset...")

    data = pd.read_csv(DATA_FILE)

    # Separate features and label
    X = data[
        ["Study_Hours", "Attendance", "Previous_Score"]
    ]

    y = data["Result"]

    # Split data into training and testing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Create ML model
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression()
    )

    # Train model
    model.fit(X_train, y_train)

    # Test model
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\nModel training completed!")
    print("Model accuracy:", round(accuracy * 100, 2), "%")

    return model


def predict_student(model):

    print("\nEnter New Student Details")

    try:
        study_hours = float(input("Study hours per day: "))
        attendance = float(input("Attendance percentage: "))
        previous_score = float(input("Previous score: "))

        if not 0 <= study_hours <= 24:
            print("Study hours must be between 0 and 24.")
            return

        if not 0 <= attendance <= 100:
            print("Attendance must be between 0 and 100.")
            return

        if not 0 <= previous_score <= 100:
            print("Previous score must be between 0 and 100.")
            return

        new_student = pd.DataFrame(
            [[study_hours, attendance, previous_score]],
            columns=[
                "Study_Hours",
                "Attendance",
                "Previous_Score"
            ]
        )

        result = model.predict(new_student)[0]

        print("\nPrediction Result:", result)

        print(
            "Note: This is only a learning demonstration, "
            "not a reliable prediction of actual exam results."
        )

    except ValueError:
        print("Please enter valid numbers.")


def main():

    print("=" * 45)
    print(" STUDENT PERFORMANCE PREDICTION SYSTEM")
    print("=" * 45)

    model = train_model()

    while True:

        print("\n1. Predict Student Result")
        print("2. View Dataset")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            predict_student(model)

        elif choice == "2":
            data = pd.read_csv(DATA_FILE)
            print("\nStudent Dataset:")
            print(data.to_string(index=False))

        elif choice == "3":
            print("Program closed.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()