import pandas as pd
import os

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(os.path.abspath(__file__))),
    "sales_data.csv"
)

OUTPUT_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "cleaned_sales_data.csv"
)


def load_data():
    try:
        return pd.read_csv(DATA_FILE)
    except FileNotFoundError:
        print("Error: sales_data.csv was not found.")
        return None
    except pd.errors.EmptyDataError:
        print("Error: The CSV file is empty.")
        return None


def view_sales(df):
    print("\n========== ALL SALES RECORDS ==========")
    print(df.to_string(index=False))


def sales_summary(df):
    print("\n========== SALES SUMMARY ==========")

    total_sales = (df["Quantity"] * df["Price"]).sum()
    total_orders = len(df)
    average_order = total_sales / total_orders if total_orders else 0

    print("Total orders:", total_orders)
    print("Total revenue: Rs.", round(total_sales, 2))
    print("Average revenue per order: Rs.", round(average_order, 2))

    if not df.empty:
        best = df.assign(
            Revenue=df["Quantity"] * df["Price"]
        ).sort_values("Revenue", ascending=False).iloc[0]

        print("Highest-revenue product:", best["Product"])
        print("Revenue from that order: Rs.", best["Revenue"])


def filter_product(df):
    product = input("Enter product name: ").strip()

    result = df[
        df["Product"].str.lower() == product.lower()
    ]

    if result.empty:
        print("No matching product found.")
    else:
        print(result.to_string(index=False))


def category_report(df):
    print("\n========== CATEGORY REPORT ==========")

    report = df.assign(
        Revenue=df["Quantity"] * df["Price"]
    ).groupby("Category")["Revenue"].sum()

    print(report)


def check_data_quality(df):
    print("\n========== DATA QUALITY ==========")
    print("Missing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())


def clean_data(df):
    cleaned = df.drop_duplicates().copy()

    cleaned["Quantity"] = pd.to_numeric(
        cleaned["Quantity"], errors="coerce"
    )
    cleaned["Price"] = pd.to_numeric(
        cleaned["Price"], errors="coerce"
    )

    cleaned = cleaned.dropna(
        subset=["Order_ID", "Product", "Category"]
    )

    cleaned["Quantity"] = cleaned["Quantity"].fillna(
        cleaned["Quantity"].median()
    )
    cleaned["Price"] = cleaned["Price"].fillna(
        cleaned["Price"].median()
    )

    cleaned.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaned dataset saved to:", OUTPUT_FILE)
    print("Original rows:", len(df))
    print("Cleaned rows:", len(cleaned))


def main():
    print("===================================")
    print("      SMART SALES DATA ANALYZER")
    print("===================================")

    df = load_data()

    if df is None:
        return

    required = {
        "Order_ID", "Product", "Category", "Quantity", "Price"
    }

    if not required.issubset(df.columns):
        print("Error: CSV is missing required columns.")
        return

    for column in ["Quantity", "Price"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["Quantity", "Price"])

    while True:
        print("\n1. View all sales")
        print("2. Sales summary")
        print("3. Search by product")
        print("4. Category-wise report")
        print("5. Check data quality")
        print("6. Clean and export dataset")
        print("7. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            view_sales(df)
        elif choice == "2":
            sales_summary(df)
        elif choice == "3":
            filter_product(df)
        elif choice == "4":
            category_report(df)
        elif choice == "5":
            check_data_quality(df)
        elif choice == "6":
            clean_data(df)
        elif choice == "7":
            print("Thank you for using Sales Data Analyzer!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()