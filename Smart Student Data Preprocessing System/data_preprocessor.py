import pandas as pd
import os

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "student_data.csv")
TRAIN_FILE = os.path.join(BASE_DIR, "processed_train.csv")
TEST_FILE = os.path.join(BASE_DIR, "processed_test.csv")
REPORT_FILE = os.path.join(BASE_DIR, "preprocessing_report.txt")


def load_data():
    try:
        df = pd.read_csv(DATA_FILE)

        required = {
            "Student_ID", "Study_Hours", "Attendance",
            "Previous_Score", "City", "Study_Method", "Result"
        }

        if not required.issubset(df.columns):
            print("Error: Required columns are missing.")
            return None

        return df

    except FileNotFoundError:
        print("Error: student_data.csv was not found.")
        return None
    except pd.errors.EmptyDataError:
        print("Error: CSV file is empty.")
        return None


def inspect_data(df):
    print("\n========== DATASET INFORMATION ==========")

    print("Dataset shape:", df.shape)

    print("\nFirst five records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:", df.duplicated().sum())


def preprocess_data(df):
    print("\n========== DATA PREPROCESSING ==========")

    # Remove duplicate records
    df = df.drop_duplicates().copy()

    # Remove rows with missing target values
    df = df.dropna(subset=["Result"])

    # Separate features and target
    X = df.drop(columns=["Student_ID", "Result"])
    y = df["Result"]

    numeric_features = [
        "Study_Hours",
        "Attendance",
        "Previous_Score"
    ]

    categorical_features = [
        "City",
        "Study_Method"
    ]

    # Numerical preprocessing
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    # Categorical preprocessing
    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(
            handle_unknown="ignore",
            sparse_output=False
        ))
    ])

    # Combine preprocessing steps
    preprocessor = ColumnTransformer(transformers=[
        ("num", numeric_pipeline, numeric_features),
        ("cat", categorical_pipeline, categorical_features)
    ])

    # Split data BEFORE fitting preprocessing
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Learn transformations from training data only
    X_train_processed = preprocessor.fit_transform(X_train)

    # Apply the same transformations to test data
    X_test_processed = preprocessor.transform(X_test)

    # Get the processed feature names
    feature_names = preprocessor.get_feature_names_out()

    # Convert processed data into DataFrames
    train_df = pd.DataFrame(
        X_train_processed,
        columns=feature_names
    )

    test_df = pd.DataFrame(
        X_test_processed,
        columns=feature_names
    )

    # Add target column
    train_df["Result"] = y_train.reset_index(drop=True)
    test_df["Result"] = y_test.reset_index(drop=True)

    # Save processed datasets
    train_df.to_csv(TRAIN_FILE, index=False)
    test_df.to_csv(TEST_FILE, index=False)

    print("Training records:", len(train_df))
    print("Testing records:", len(test_df))
    print("Processed features:", len(feature_names))

    return train_df, test_df, preprocessor


def generate_report(original_df, train_df, test_df):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("STUDENT DATA PREPROCESSING REPORT\n")
        file.write("=================================\n\n")

        file.write(f"Original records: {len(original_df)}\n")
        file.write(f"Training records: {len(train_df)}\n")
        file.write(f"Testing records: {len(test_df)}\n")

        file.write("\nProcessed training data:\n")
        file.write(train_df.to_string(index=False))

        file.write("\n\nProcessed testing data:\n")
        file.write(test_df.to_string(index=False))

    print("\nReport saved:", REPORT_FILE)


def main():
    print("========================================")
    print(" SMART STUDENT DATA PREPROCESSING SYSTEM")
    print("========================================")

    df = load_data()

    if df is None:
        return

    while True:
        print("\n1. View original dataset")
        print("2. Inspect missing values and duplicates")
        print("3. Preprocess student data")
        print("4. Generate preprocessing report")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print(df.to_string(index=False))

        elif choice == "2":
            inspect_data(df)

        elif choice == "3":
            train_df, test_df, _ = preprocess_data(df)
            print("\nTraining and testing datasets saved!")

        elif choice == "4":
            train_df, test_df, _ = preprocess_data(df)
            generate_report(df, train_df, test_df)

        elif choice == "5":
            print("Thank you for using Data Preprocessor!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()