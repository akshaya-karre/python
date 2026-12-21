from models import Event
from storage import load_events, save_events
from validators import is_valid_email


class EventManager:
    def __init__(self, file_path):
        self.file_path = file_path
        self.events = {}

        saved_events = load_events(file_path)

        for event in saved_events:
            self.events[event.event_id] = event

    def save(self):
        save_events(list(self.events.values()), self.file_path)

    def create_event(self, event_id, title, date, capacity):
        if not event_id.strip() or not title.strip() or not date.strip():
            print("Event details cannot be empty.")
            return

        if event_id in self.events:
            print("Event ID already exists.")
            return

        if capacity <= 0:
            print("Capacity must be greater than zero.")
            return

        event = Event(event_id, title, date, capacity)
        self.events[event_id] = event
        self.save()

        print("Event created successfully!")

    def show_events(self):
        if not self.events:
            print("No events available.")
            return

        print("\n--- Available Events ---")

        for event in self.events.values():
            registered = len(event.participants)
            print(
                f"{event.event_id} | {event.title} | "
                f"{event.date} | "
                f"{registered}/{event.capacity} registered"
            )

    def register_student(self, event_id, name, email):
        event = self.events.get(event_id)

        if event is None:
            print("Event not found.")
            return

        if not name.strip():
            print("Student name cannot be empty.")
            return

        if not is_valid_email(email):
            print("Please enter a valid email address.")
            return

        for participant in event.participants:
            if participant["email"].lower() == email.lower():
                print("This student is already registered.")
                return

        if len(event.participants) >= event.capacity:
            print("Sorry, this event is full.")
            return

        event.add_participant(name.strip(), email.strip())
        self.save()

        print("Student registered successfully!")

    def show_participants(self, event_id):
        event = self.events.get(event_id)

        if event is None:
            print("Event not found.")
            return

        print(f"\n--- Participants: {event.title} ---")

        if not event.participants:
            print("No registrations yet.")
            return

        for number, participant in enumerate(
            event.participants, start=1
        ):
            print(
                f"{number}. {participant['name']} "
                f"- {participant['email']}"
            )