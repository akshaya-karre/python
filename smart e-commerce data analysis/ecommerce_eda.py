import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "ecommerce_data.csv")
REPORT_FILE = os.path.join(BASE_DIR, "eda_report.txt")


def load_data():
    try:
        df = pd.read_csv(DATA_FILE)

        required = {
            "Order_ID", "Product", "Category",
            "Quantity", "Price", "City"
        }

        if not required.issubset(df.columns):
            print("Error: Required columns are missing.")
            return None

        for column in ["Quantity", "Price"]:
            df[column] = pd.to_numeric(
                df[column], errors="coerce"
            )

        df = df.dropna(
            subset=[
                "Order_ID", "Product", "Category",
                "Quantity", "Price", "City"
            ]
        )

        df = df.drop_duplicates().copy()

        df["Revenue"] = df["Quantity"] * df["Price"]

        return df

    except FileNotFoundError:
        print("Error: ecommerce_data.csv was not found.")
        return None
    except pd.errors.EmptyDataError:
        print("Error: CSV file is empty.")
        return None


def view_data(df):
    print("\n========== COMPLETE DATASET ==========")
    print(df.to_string(index=False))


def dataset_overview(df):
    print("\n========== DATASET OVERVIEW ==========")

    print("Number of rows:", df.shape[0])
    print("Number of columns:", df.shape[1])

    print("\nColumn names:")
    print(list(df.columns))

    print("\nDataset information:")
    print(df.info())

    print("\nStatistical summary:")
    print(df.describe())


def sales_analysis(df):
    print("\n========== SALES ANALYSIS ==========")

    print("Total revenue: Rs.", df["Revenue"].sum())

    print(
        "Average order revenue: Rs.",
        round(df["Revenue"].mean(), 2)
    )

    print("Total quantity sold:", df["Quantity"].sum())

    product_sales = df.groupby("Product")["Quantity"].sum()

    print("\nQuantity sold by product:")
    print(product_sales)

    print(
        "\nBest-selling product:",
        product_sales.idxmax()
    )


def category_analysis(df):
    print("\n========== CATEGORY ANALYSIS ==========")

    result = df.groupby("Category")["Revenue"].sum()

    print(result)

    print("\nCategory with highest revenue:")
    print(result.idxmax())


def city_analysis(df):
    print("\n========== CITY ANALYSIS ==========")

    result = df.groupby("City")["Revenue"].sum()

    print(result)

    print("\nCity with highest revenue:")
    print(result.idxmax())


def data_quality(df):
    print("\n========== DATA QUALITY ==========")

    original = pd.read_csv(DATA_FILE)

    print("Missing values:")
    print(original.isnull().sum())

    print("\nDuplicate rows:", original.duplicated().sum())

    print("\nClean dataset rows:", len(df))
    print("Original dataset rows:", len(original))


def correlation_analysis(df):
    print("\n========== CORRELATION ANALYSIS ==========")

    correlation = df[["Quantity", "Price", "Revenue"]].corr()

    print(correlation)

    print(
        "\nQuantity and Revenue correlation:",
        round(correlation.loc["Quantity", "Revenue"], 2)
    )


def generate_charts(df):
    print("\nGenerating EDA charts...")

    # Chart 1: Category-wise revenue
    category_sales = df.groupby("Category")["Revenue"].sum()

    plt.figure(figsize=(8, 5))
    category_sales.plot(kind="bar")
    plt.title("Category-wise Revenue")
    plt.xlabel("Category")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "category_revenue.png"))
    plt.close()

    # Chart 2: City-wise revenue
    city_sales = df.groupby("City")["Revenue"].sum()

    plt.figure(figsize=(8, 5))
    city_sales.plot(kind="bar")
    plt.title("City-wise Revenue")
    plt.xlabel("City")
    plt.ylabel("Revenue (Rs.)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "city_revenue.png"))
    plt.close()

    # Chart 3: Revenue distribution
    plt.figure(figsize=(8, 5))
    plt.hist(df["Revenue"], bins=5, edgecolor="black")
    plt.title("Order Revenue Distribution")
    plt.xlabel("Revenue (Rs.)")
    plt.ylabel("Number of Orders")
    plt.tight_layout()
    plt.savefig(os.path.join(BASE_DIR, "revenue_distribution.png"))
    plt.close()

    print("Three charts saved successfully!")


def generate_report(df):
    total_revenue = df["Revenue"].sum()
    average_revenue = df["Revenue"].mean()

    category_sales = df.groupby("Category")["Revenue"].sum()
    city_sales = df.groupby("City")["Revenue"].sum()
    product_quantity = df.groupby("Product")["Quantity"].sum()

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("SMART E-COMMERCE EDA REPORT\n")
        file.write("===========================\n\n")

        file.write(f"Total orders: {len(df)}\n")
        file.write(f"Total revenue: Rs. {total_revenue}\n")
        file.write(f"Average order revenue: Rs. {average_revenue:.2f}\n")

        file.write("\nCATEGORY-WISE REVENUE\n")
        file.write(str(category_sales))

        file.write("\n\nCITY-WISE REVENUE\n")
        file.write(str(city_sales))

        file.write("\n\nPRODUCT QUANTITY\n")
        file.write(str(product_quantity))

    print("\nEDA report saved:", REPORT_FILE)


def main():
    print("======================================")
    print(" SMART E-COMMERCE DATA ANALYSIS SYSTEM")
    print("======================================")

    df = load_data()

    if df is None or df.empty:
        print("No valid data available for analysis.")
        return

    while True:
        print("\n1. View complete dataset")
        print("2. Dataset overview")
        print("3. Sales analysis")
        print("4. Category analysis")
        print("5. City analysis")
        print("6. Data quality check")
        print("7. Correlation analysis")
        print("8. Generate charts")
        print("9. Generate EDA report")
        print("10. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_data(df)
        elif choice == "2":
            dataset_overview(df)
        elif choice == "3":
            sales_analysis(df)
        elif choice == "4":
            category_analysis(df)
        elif choice == "5":
            city_analysis(df)
        elif choice == "6":
            data_quality(df)
        elif choice == "7":
            correlation_analysis(df)
        elif choice == "8":
            generate_charts(df)
        elif choice == "9":
            generate_report(df)
        elif choice == "10":
            print("Thank you for using E-commerce EDA!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()