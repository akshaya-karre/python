import json
import shutil
from pathlib import Path
from datetime import datetime

# Project folders
BASE_DIR = Path(__file__).resolve().parent
VAULT_DIR = BASE_DIR / "Document_Vault"
DATABASE_FILE = BASE_DIR / "documents.json"

VAULT_DIR.mkdir(exist_ok=True)


class DocuVault:

    def __init__(self):
        self.documents = self.load_data()

    def load_data(self):
        if DATABASE_FILE.exists():
            try:
                with open(DATABASE_FILE, "r", encoding="utf-8") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                print("Could not read database. Starting a new one.")
        return []

    def save_data(self):
        with open(DATABASE_FILE, "w", encoding="utf-8") as file:
            json.dump(self.documents, file, indent=4)

    def add_document(self):
        source = input("Enter the full path of your document: ").strip()
        source = Path(source.strip('"')).expanduser()

        if not source.is_file():
            print("File not found. Please check the path.")
            return

        category = input(
            "Enter category (Work/Study/Personal/Other): "
        ).strip().title()

        if not category:
            category = "Other"

        category_folder = VAULT_DIR / category
        category_folder.mkdir(parents=True, exist_ok=True)

        destination = category_folder / source.name

        if destination.exists():
            print("A document with this name already exists in this category.")
            return

        try:
            shutil.copy2(source, destination)

            document = {
                "name": source.name,
                "category": category,
                "stored_path": str(destination),
                "size_kb": round(destination.stat().st_size / 1024, 2),
                "added_on": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            self.documents.append(document)
            self.save_data()

            print("\nDocument added successfully!")

        except OSError as error:
            print("Could not add document:", error)

    def view_documents(self):
        if not self.documents:
            print("\nNo documents stored yet.")
            return

        print("\n========== ALL DOCUMENTS ==========")

        for number, doc in enumerate(self.documents, start=1):
            print(f"\nDocument {number}")
            print("Name:", doc["name"])
            print("Category:", doc["category"])
            print("Size:", doc["size_kb"], "KB")
            print("Added:", doc["added_on"])

    def search_document(self):
        keyword = input("Enter document name to search: ").strip().lower()

        results = [
            doc for doc in self.documents
            if keyword in doc["name"].lower()
        ]

        if results:
            print("\nSearch results:")
            for doc in results:
                print(f"- {doc['name']} ({doc['category']})")
        else:
            print("No matching documents found.")

    def search_category(self):
        category = input("Enter category: ").strip().lower()

        results = [
            doc for doc in self.documents
            if doc["category"].lower() == category
        ]

        if results:
            print("\nDocuments in this category:")
            for doc in results:
                print("-", doc["name"])
        else:
            print("No documents found in this category.")

    def show_summary(self):
        total = len(self.documents)

        if total == 0:
            print("\nNo documents available for summary.")
            return

        categories = {}

        for doc in self.documents:
            category = doc["category"]
            categories[category] = categories.get(category, 0) + 1

        total_size = sum(doc["size_kb"] for doc in self.documents)

        print("\n========== VAULT SUMMARY ==========")
        print("Total documents:", total)
        print("Total storage:", round(total_size, 2), "KB")

        print("\nCategory summary:")
        for category, count in categories.items():
            print(f"{category}: {count} document(s)")


def main():
    app = DocuVault()

    while True:
        print("\n========== DOCUVAULT ==========")
        print("1. Add Document")
        print("2. View All Documents")
        print("3. Search Document")
        print("4. Search by Category")
        print("5. View Vault Summary")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            app.add_document()
        elif choice == "2":
            app.view_documents()
        elif choice == "3":
            app.search_document()
        elif choice == "4":
            app.search_category()
        elif choice == "5":
            app.show_summary()
        elif choice == "6":
            print("Thank you for using DocuVault!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()