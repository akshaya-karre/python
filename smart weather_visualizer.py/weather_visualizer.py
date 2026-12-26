import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "weather_data.csv")


def load_data():
    try:
        df = pd.read_csv(DATA_FILE)

        required_columns = {
            "Month", "Temperature", "Rainfall"
        }

        if not required_columns.issubset(df.columns):
            print("Error: Required columns are missing.")
            return None

        df["Temperature"] = pd.to_numeric(
            df["Temperature"], errors="coerce"
        )
        df["Rainfall"] = pd.to_numeric(
            df["Rainfall"], errors="coerce"
        )

        df = df.dropna(
            subset=["Month", "Temperature", "Rainfall"]
        )

        if df.empty:
            print("No valid weather records found.")
            return None

        return df

    except FileNotFoundError:
        print("Error: weather_data.csv was not found.")
        return None
    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
        return None


def view_records(df):
    print("\n========== WEATHER RECORDS ==========")
    print(df.to_string(index=False))


def show_summary(df):
    print("\n========== WEATHER SUMMARY ==========")

    print("Average temperature:",
          round(df["Temperature"].mean(), 2), "°C")

    print("Highest temperature:",
          df["Temperature"].max(), "°C")

    print("Lowest temperature:",
          df["Temperature"].min(), "°C")

    print("Total rainfall:",
          df["Rainfall"].sum(), "mm")


def temperature_chart(df):
    plt.figure(figsize=(10, 5))

    plt.plot(
        df["Month"],
        df["Temperature"],
        marker="o",
        linewidth=2
    )

    plt.title("Monthly Temperature Trends")
    plt.xlabel("Month")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(os.path.join(BASE_DIR, "temperature_chart.png"))
    plt.show()
    plt.close()


def rainfall_chart(df):
    plt.figure(figsize=(10, 5))

    plt.bar(df["Month"], df["Rainfall"])

    plt.title("Monthly Rainfall Comparison")
    plt.xlabel("Month")
    plt.ylabel("Rainfall (mm)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(os.path.join(BASE_DIR, "rainfall_chart.png"))
    plt.show()
    plt.close()


def distribution_chart(df):
    plt.figure(figsize=(8, 5))

    plt.hist(
        df["Temperature"],
        bins=6,
        edgecolor="black"
    )

    plt.title("Temperature Distribution")
    plt.xlabel("Temperature (°C)")
    plt.ylabel("Number of Months")
    plt.tight_layout()

    plt.savefig(os.path.join(BASE_DIR, "temperature_distribution.png"))
    plt.show()
    plt.close()


def weather_dashboard(df):
    fig, axes = plt.subplots(2, 1, figsize=(11, 9))

    axes[0].plot(
        df["Month"],
        df["Temperature"],
        marker="o"
    )
    axes[0].set_title("Monthly Temperature")
    axes[0].set_ylabel("Temperature (°C)")
    axes[0].tick_params(axis="x", rotation=45)
    axes[0].grid(True)

    axes[1].bar(df["Month"], df["Rainfall"])
    axes[1].set_title("Monthly Rainfall")
    axes[1].set_ylabel("Rainfall (mm)")
    axes[1].tick_params(axis="x", rotation=45)

    fig.suptitle("SMART WEATHER DASHBOARD")
    fig.tight_layout()

    fig.savefig(os.path.join(BASE_DIR, "weather_dashboard.png"))
    plt.show()
    plt.close()


def main():
    print("====================================")
    print("   SMART WEATHER VISUALIZATION")
    print("====================================")

    df = load_data()

    if df is None:
        return

    while True:
        print("\n1. View weather records")
        print("2. Weather summary")
        print("3. Temperature line chart")
        print("4. Rainfall bar chart")
        print("5. Temperature histogram")
        print("6. Generate complete dashboard")
        print("7. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_records(df)

        elif choice == "2":
            show_summary(df)

        elif choice == "3":
            temperature_chart(df)

        elif choice == "4":
            rainfall_chart(df)

        elif choice == "5":
            distribution_chart(df)

        elif choice == "6":
            weather_dashboard(df)

        elif choice == "7":
            print("Thank you for using Weather Visualizer!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()