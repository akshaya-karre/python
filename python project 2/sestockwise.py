import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "inventory.json"
LOW_STOCK_LIMIT = 5


class StockWise:

    def __init__(self):
        self.products = self.load_data()

    def load_data(self):
        if DATABASE_FILE.exists():
            try:
                with open(DATABASE_FILE, "r", encoding="utf-8") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                print("Database could not be read. Starting empty.")
        return []

    def save_data(self):
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(self.products, file, indent=4)

    def find_product(self, product_id):
        for product in self.products:
            if product["id"] == product_id:
                return product
        return None

    def add_product(self):
        print("\n--- ADD NEW PRODUCT ---")

        product_id = input("Enter product ID: ").strip()

        if not product_id:
            print("Product ID cannot be empty.")
            return

        if self.find_product(product_id):
            print("This product ID already exists.")
            return

        name = input("Enter product name: ").strip()
        category = input("Enter category: ").strip()

        if not name or not category:
            print("Product name and category are required.")
            return

        try:
            price = float(input("Enter price: "))
            quantity = int(input("Enter quantity: "))

            if price < 0 or quantity < 0:
                print("Price and quantity cannot be negative.")
                return

            product = {
                "id": product_id,
                "name": name,
                "category": category,
                "price": price,
                "quantity": quantity,
                "added_on": datetime.now().strftime("%Y-%m-%d")
            }

            self.products.append(product)
            self.save_data()

            print("Product added successfully!")

        except ValueError:
            print("Please enter a valid price and quantity.")

    def view_products(self):
        print("\n--- INVENTORY ---")

        if not self.products:
            print("No products available.")
            return

        for product in self.products:
            print("\nProduct ID:", product["id"])
            print("Name:", product["name"])
            print("Category:", product["category"])
            print("Price: Rs.", product["price"])
            print("Quantity:", product["quantity"])

    def search_product(self):
        keyword = input("Enter product name: ").strip().lower()

        results = [
            p for p in self.products
            if keyword in p["name"].lower()
        ]

        if results:
            print("\n--- SEARCH RESULTS ---")
            for product in results:
                print(
                    product["id"],
                    "-",
                    product["name"],
                    "- Quantity:",
                    product["quantity"]
                )
        else:
            print("No matching product found.")

    def update_stock(self):
        product_id = input("Enter product ID: ").strip()
        product = self.find_product(product_id)

        if not product:
            print("Product not found.")
            return

        try:
            quantity = int(input("Enter new quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative.")
                return

            product["quantity"] = quantity
            self.save_data()

            print("Stock updated successfully!")

        except ValueError:
            print("Enter a valid whole number.")

    def low_stock_report(self):
        print("\n--- LOW STOCK ALERT ---")

        low_stock = [
            p for p in self.products
            if p["quantity"] <= LOW_STOCK_LIMIT
        ]

        if not low_stock:
            print("No low-stock products.")
            return

        for product in low_stock:
            print(
                product["name"],
                "- Remaining:",
                product["quantity"]
            )

    def inventory_summary(self):
        total_products = len(self.products)

        total_units = sum(
            p["quantity"] for p in self.products
        )

        total_value = sum(
            p["price"] * p["quantity"]
            for p in self.products
        )

        print("\n--- INVENTORY SUMMARY ---")
        print("Different products:", total_products)
        print("Total units:", total_units)
        print("Total inventory value: Rs.", round(total_value, 2))

    def main_menu(self):
        while True:
            print("\n========== STOCKWISE ==========")
            print("1. Add Product")
            print("2. View All Products")
            print("3. Search Product")
            print("4. Update Stock")
            print("5. Low Stock Report")
            print("6. Inventory Summary")
            print("7. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.view_products()
            elif choice == "3":
                self.search_product()
            elif choice == "4":
                self.update_stock()
            elif choice == "5":
                self.low_stock_report()
            elif choice == "6":
                self.inventory_summary()
            elif choice == "7":
                print("Thank you for using StockWise!")
                break
            else:
                print("Invalid choice. Try again.")


if __name__ == "__main__":
    app = StockWise()
    app.main_menu()