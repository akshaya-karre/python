import json
from pathlib import Path
from datetime import date, timedelta


DATA_FILE = Path(__file__).with_name("library_data.json")
LOAN_DAYS = 14


class Book:

    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True
        self.borrower = None
        self.borrow_date = None
        self.due_date = None

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "available": self.available,
            "borrower": self.borrower,
            "borrow_date": self.borrow_date,
            "due_date": self.due_date
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(
            data["book_id"],
            data["title"],
            data["author"]
        )

        book.available = data["available"]
        book.borrower = data.get("borrower")
        book.borrow_date = data.get("borrow_date")
        book.due_date = data.get("due_date")

        return book


class Library:

    def __init__(self):
        self.books = []
        self.load_books()

    # Load previously saved books
    def load_books(self):
        if not DATA_FILE.exists():
            return

        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)

            self.books = [
                Book.from_dict(item) for item in data
            ]

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Warning: Library data could not be loaded.")

    # Save books permanently
    def save_books(self):
        data = [book.to_dict() for book in self.books]

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    # Find a book by its ID
    def find_book(self, book_id):
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                return book

        return None

    # Add a new book
    def add_book(self, book_id, title, author):

        if self.find_book(book_id):
            print("A book with this ID already exists.")
            return

        book = Book(book_id, title, author)
        self.books.append(book)

        self.save_books()
        print("Book added successfully!")

    # Search by ID, title or author
    def search_books(self, keyword):

        results = [
            book for book in self.books
            if keyword.lower() in (
                book.book_id + " " +
                book.title + " " +
                book.author
            ).lower()
        ]

        if not results:
            print("No matching books found.")
            return

        for book in results:
            self.display_book(book)

    # Display one book
    def display_book(self, book):

        status = "Available" if book.available else "Borrowed"

        print("\nBook ID:", book.book_id)
        print("Title:", book.title)
        print("Author:", book.author)
        print("Status:", status)

        if not book.available:
            print("Borrower:", book.borrower)
            print("Borrowed on:", book.borrow_date)
            print("Due date:", book.due_date)

            if date.fromisoformat(book.due_date) < date.today():
                print("NOTICE: This book is overdue!")

        print("--------------------------")

    # Display all books
    def display_books(self):

        if not self.books:
            print("No books registered.")
            return

        for book in self.books:
            self.display_book(book)

    # Display only available books
    def display_available_books(self):

        available = [
            book for book in self.books
            if book.available
        ]

        if not available:
            print("No books are currently available.")
            return

        for book in available:
            self.display_book(book)

    # Borrow a book
    def borrow_book(self, book_id, borrower):

        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if not book.available:
            print("This book is already borrowed.")
            return

        today = date.today()
        due = today + timedelta(days=LOAN_DAYS)

        book.available = False
        book.borrower = borrower
        book.borrow_date = today.isoformat()
        book.due_date = due.isoformat()

        self.save_books()

        print("Book borrowed successfully!")
        print("Borrower:", borrower)
        print("Due date:", due)

    # Return a book
    def return_book(self, book_id):

        book = self.find_book(book_id)

        if book is None:
            print("Book not found.")
            return

        if book.available:
            print("This book has not been borrowed.")
            return

        borrower = book.borrower

        book.available = True
        book.borrower = None
        book.borrow_date = None
        book.due_date = None

        self.save_books()

        print("Book returned successfully!")
        print("Returned by:", borrower)

    # Display overdue books
    def display_overdue_books(self):

        today = date.today()
        overdue = [
            book for book in self.books
            if not book.available
            and date.fromisoformat(book.due_date) < today
        ]

        if not overdue:
            print("There are no overdue books.")
            return

        print("\n===== OVERDUE BOOKS =====")

        for book in overdue:
            self.display_book(book)


def main():

    library = Library()

    while True:

        print("\n===== SMART LIBRARY MANAGEMENT =====")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book")
        print("4. Display Available Books")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Display Overdue Books")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            book_id = input("Enter book ID: ").strip()
            title = input("Enter book title: ").strip()
            author = input("Enter author name: ").strip()

            if not book_id or not title or not author:
                print("All fields are required.")
                continue

            library.add_book(book_id, title, author)

        elif choice == "2":
            library.display_books()

        elif choice == "3":

            keyword = input("Enter ID, title or author: ").strip()

            if keyword:
                library.search_books(keyword)
            else:
                print("Search keyword cannot be empty.")

        elif choice == "4":
            library.display_available_books()

        elif choice == "5":

            book_id = input("Enter book ID: ").strip()
            borrower = input("Enter borrower name: ").strip()

            if not book_id or not borrower:
                print("Both fields are required.")
                continue

            library.borrow_book(book_id, borrower)

        elif choice == "6":

            book_id = input("Enter book ID: ").strip()
            library.return_book(book_id)

        elif choice == "7":
            library.display_overdue_books()

        elif choice == "8":
            print("Library data saved. Program closed.")
            break

        else:
            print("Please select a number from 1 to 8.")


if __name__ == "__main__":
    main()