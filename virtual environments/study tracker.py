import json
import os

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()
DATA_FILE = "study_sessions.json"


class StudyTracker:

    def __init__(self):
        self.sessions = self.load_sessions()

    def load_sessions(self):
        if not os.path.exists(DATA_FILE):
            return []

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            console.print("[red]Could not load saved records.[/red]")
            return []

    def save_sessions(self):
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(self.sessions, file, indent=4)

    def add_session(self):
        console.print("\n[bold cyan]Add Study Session[/bold cyan]")

        subject = input("Enter subject: ").strip()
        topic = input("Enter topic: ").strip()

        if not subject or not topic:
            console.print("[red]Subject and topic cannot be empty.[/red]")
            return

        try:
            duration = int(input("Study duration (minutes): "))

            if duration <= 0:
                console.print("[red]Duration must be positive.[/red]")
                return

        except ValueError:
            console.print("[red]Enter a valid whole number.[/red]")
            return

        session = {
            "subject": subject,
            "topic": topic,
            "duration": duration
        }

        self.sessions.append(session)
        self.save_sessions()

        console.print(
            Panel(
                f"Subject: {subject}\n"
                f"Topic: {topic}\n"
                f"Duration: {duration} minutes",
                title="[green]Session Added Successfully[/green]"
            )
        )

    def view_sessions(self):
        if not self.sessions:
            console.print("[yellow]No study sessions recorded.[/yellow]")
            return

        table = Table(title="Your Study Sessions")
        table.add_column("No.", style="cyan")
        table.add_column("Subject", style="green")
        table.add_column("Topic", style="white")
        table.add_column("Duration", justify="right")

        for number, session in enumerate(self.sessions, start=1):
            table.add_row(
                str(number),
                session["subject"],
                session["topic"],
                f"{session['duration']} min"
            )

        console.print(table)

    def total_study_time(self):
        total = sum(
            session["duration"] for session in self.sessions
        )

        hours = total // 60
        minutes = total % 60

        console.print(
            Panel(
                f"[bold green]{hours} hours and {minutes} minutes[/bold green]",
                title="Total Study Time"
            )
        )

    def subject_summary(self):
        if not self.sessions:
            console.print("[yellow]No data available.[/yellow]")
            return

        totals = {}

        for session in self.sessions:
            subject = session["subject"].title()
            totals[subject] = (
                totals.get(subject, 0) + session["duration"]
            )

        table = Table(title="Subject-wise Study Summary")
        table.add_column("Subject", style="cyan")
        table.add_column("Total Minutes", justify="right")

        for subject, duration in totals.items():
            table.add_row(subject, str(duration))

        console.print(table)

    def run(self):
        while True:
            console.print(
                Panel(
                    "[1] Add study session\n"
                    "[2] View all sessions\n"
                    "[3] Total study time\n"
                    "[4] Subject-wise summary\n"
                    "[5] Exit",
                    title="[bold cyan]SMART STUDY TRACKER[/bold cyan]"
                )
            )

            choice = input("Choose an option: ").strip()

            if choice == "1":
                self.add_session()
            elif choice == "2":
                self.view_sessions()
            elif choice == "3":
                self.total_study_time()
            elif choice == "4":
                self.subject_summary()
            elif choice == "5":
                console.print("[green]Thank you for using Study Tracker![/green]")
                break
            else:
                console.print("[red]Invalid choice. Try again.[/red]")


if __name__ == "__main__":
    tracker = StudyTracker()
    tracker.run()