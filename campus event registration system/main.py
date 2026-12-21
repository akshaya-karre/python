import os

from manager import EventManager


DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "data",
    "events.json"
)


def main():
    manager = EventManager(DATA_FILE)

    while True:
        print("\n===== CAMPUS EVENT REGISTRATION =====")
        print("1. Create event")
        print("2. View events")
        print("3. Register student")
        print("4. View participants")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                event_id = input("Event ID: ").strip()
                title = input("Event title: ").strip()
                date = input("Event date: ").strip()
                capacity = int(input("Maximum participants: "))

                manager.create_event(
                    event_id, title, date, capacity
                )

            elif choice == "2":
                manager.show_events()

            elif choice == "3":
                event_id = input("Event ID: ").strip()
                name = input("Student name: ").strip()
                email = input("Student email: ").strip()

                manager.register_student(
                    event_id, name, email
                )

            elif choice == "4":
                event_id = input("Event ID: ").strip()
                manager.show_participants(event_id)

            elif choice == "5":
                print("Thank you for using Campus Event Manager!")
                break

            else:
                print("Invalid choice. Select 1 to 5.")

        except ValueError:
            print("Please enter a valid number for capacity.")


if __name__ == "__main__":
    main()