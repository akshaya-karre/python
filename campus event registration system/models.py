class Event:
    def __init__(self, event_id, title, date, capacity):
        self.event_id = event_id
        self.title = title
        self.date = date
        self.capacity = capacity
        self.participants = []

    def add_participant(self, name, email):
        self.participants.append({
            "name": name,
            "email": email
        })

    def to_dict(self):
        return {
            "event_id": self.event_id,
            "title": self.title,
            "date": self.date,
            "capacity": self.capacity,
            "participants": self.participants
        }

    @classmethod
    def from_dict(cls, data):
        event = cls(
            data["event_id"],
            data["title"],
            data["date"],
            data["capacity"]
        )
        event.participants = data.get("participants", [])
        return event