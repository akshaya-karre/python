import csv
import os
import numpy as np

DATA_FILE = "sensor_readings.csv"


def create_sample_data():
    if os.path.exists(DATA_FILE):
        return

    readings = [
        ["Reading_ID", "Temperature"],
        [1, 24],
        [2, 25],
        [3, 23],
        [4, 26],
        [5, 24],
        [6, 25],
        [7, 24],
        [8, 26],
        [9, 55],
        [10, 23],
        [11, 24],
        [12, 10]
    ]

    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(readings)

    print("Sample sensor data created!")


def load_data():
    data = np.genfromtxt(
        DATA_FILE,
        delimiter=",",
        skip_header=1,
        dtype=float
    )

    if data.size == 0:
        raise ValueError("The sensor dataset is empty.")

    data = np.atleast_2d(data)

    if data.shape[1] < 2:
        raise ValueError("The CSV must contain two columns.")

    readings = data[:, 1]

    if not np.all(np.isfinite(readings)):
        raise ValueError("The dataset contains missing or invalid readings.")

    return readings


def analyze_data(readings):
    print("\n========== SENSOR DATA ANALYSIS ==========")

    print("Total readings:", len(readings))
    print("Average temperature:", round(np.mean(readings), 2))
    print("Highest temperature:", np.max(readings))
    print("Lowest temperature:", np.min(readings))
    print("Median temperature:", np.median(readings))
    print("Standard deviation:", round(np.std(readings), 2))


def detect_anomalies(readings):
    print("\n========== ANOMALY DETECTION ==========")

    mean = np.mean(readings)
    std = np.std(readings)

    if std == 0:
        print("No unusual readings detected.")
        return

    # Calculate how far each reading is from the mean
    z_scores = (readings - mean) / std

    # Values with an absolute z-score above 1.5
    # are flagged for review in this demonstration.
    anomaly_indices = np.where(np.abs(z_scores) > 1.5)[0]

    if len(anomaly_indices) == 0:
        print("No unusual readings detected.")
    else:
        print("Unusual readings found:")

        for index in anomaly_indices:
            print(
                f"Reading {index + 1}: "
                f"{readings[index]} degrees"
            )

    print("\nNote: These are statistical alerts, not proof of sensor failure.")


def show_temperature_report(readings):
    print("\n========== TEMPERATURE REPORT ==========")

    print("Readings:", readings)
    print("Total temperature:", np.sum(readings))
    print("Average:", round(np.mean(readings), 2))
    print("Variance:", round(np.var(readings), 2))


def main():
    print("======================================")
    print("    SMART SENSOR DATA ANALYZER")
    print("======================================")

    try:
        create_sample_data()
        readings = load_data()

        while True:
            print("\n1. View sensor readings")
            print("2. Analyze sensor data")
            print("3. Detect unusual readings")
            print("4. View temperature report")
            print("5. Exit")

            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                print("\nSensor readings:")
                print(readings)

            elif choice == "2":
                analyze_data(readings)

            elif choice == "3":
                detect_anomalies(readings)

            elif choice == "4":
                show_temperature_report(readings)

            elif choice == "5":
                print("Thank you for using Smart Sensor Analyzer!")
                break

            else:
                print("Invalid choice. Please try again.")

    except (OSError, ValueError) as error:
        print("Unable to process sensor data:", error)


if __name__ == "__main__":
    main()
