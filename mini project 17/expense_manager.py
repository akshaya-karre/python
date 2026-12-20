class Expense:
    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category

    def __str__(self):
        return (
            f"{self.title} | "
            f"₹{self.amount:.2f} | "
            f"{self.category}"
        )

    def __repr__(self):
        return (
            f"Expense('{self.title}', "
            f"{self.amount}, '{self.category}')"
        )


class ExpenseTracker:
    app_name = "Smart Expense Manager"

    def __init__(self):
        self.expenses = []
        self.monthly_budget = 0.0

    @classmethod
    def get_app_name(cls):
        return cls.app_name

    @staticmethod
    def format_currency(amount):
        return f"₹{amount:.2f}"

    @staticmethod
    def is_valid_amount(amount):
        return amount > 0

    def add_expense(self, title, amount, category):
        if not title.strip() or not category.strip():
            print("Title and category cannot be empty.")
            return

        if not self.is_valid_amount(amount):
            print("Amount must be greater than zero.")
            return

        expense = Expense(title, amount, category)
        self.expenses.append(expense)
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return

        print("\n--- All Expenses ---")
        for number, expense in enumerate(self.expenses, start=1):
            print(f"{number}. {expense}")

    def calculate_total(self):
        total = sum(
            expense.amount for expense in self.expenses
        )
        print("Total spending:", self.format_currency(total))

    def category_summary(self):
        if not self.expenses:
            print("No expenses to summarize.")
            return

        totals = {}

        for expense in self.expenses:
            category = expense.category.title()
            totals[category] = (
                totals.get(category, 0) + expense.amount
            )

        print("\n--- Category Summary ---")
        for category, amount in totals.items():
            print(
                category,
                ":",
                self.format_currency(amount)
            )

    def search_category(self, category):
        matches = [
            expense for expense in self.expenses
            if expense.category.lower() == category.lower()
        ]

        if not matches:
            print("No expenses found in this category.")
            return

        print(f"\n--- {category.title()} Expenses ---")
        for expense in matches:
            print(expense)

    def set_budget(self, amount):
        if amount <= 0:
            print("Budget must be greater than zero.")
            return

        self.monthly_budget = amount
        print("Monthly budget updated!")

    def check_budget(self):
        if self.monthly_budget <= 0:
            print("Please set a monthly budget first.")
            return

        total = sum(
            expense.amount for expense in self.expenses
        )

        remaining = self.monthly_budget - total

        print("Monthly budget:", self.format_currency(
            self.monthly_budget
        ))
        print("Total spending:", self.format_currency(total))

        if remaining >= 0:
            print("Remaining budget:", self.format_currency(
                remaining
            ))
        else:
            print("Budget exceeded by:", self.format_currency(
                abs(remaining)
            ))


def main():
    tracker = ExpenseTracker()

    print("=" * 40)
    print(ExpenseTracker.get_app_name())
    print("=" * 40)

    while True:
        print("\n1. Add expense")
        print("2. View all expenses")
        print("3. Calculate total spending")
        print("4. Category summary")
        print("5. Search by category")
        print("6. Set monthly budget")
        print("7. Check remaining budget")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Expense title: ").strip()
                amount = float(input("Amount: "))
                category = input("Category: ").strip()

                tracker.add_expense(title, amount, category)

            elif choice == "2":
                tracker.view_expenses()

            elif choice == "3":
                tracker.calculate_total()

            elif choice == "4":
                tracker.category_summary()

            elif choice == "5":
                category = input("Enter category: ").strip()
                tracker.search_category(category)

            elif choice == "6":
                amount = float(input("Enter monthly budget: "))
                tracker.set_budget(amount)

            elif choice == "7":
                tracker.check_budget()

            elif choice == "8":
                print("Thank you for using Expense Manager!")
                break

            else:
                print("Invalid choice. Please select 1 to 8.")

        except ValueError:
            print("Invalid amount. Please enter a number.")


if __name__ == "__main__":
    main()
