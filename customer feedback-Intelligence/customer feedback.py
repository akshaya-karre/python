import os
from datetime import datetime

import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob


DATA_FILE = "customer_feedback.csv"
CHART_FILE = "sentiment_report.png"

COLUMNS = [
    "Date",
    "Customer",
    "Feedback",
    "Sentiment",
    "Score"
]

COMPLAINT_KEYWORDS = [
    "delay",
    "late",
    "broken",
    "damaged",
    "poor",
    "bad",
    "slow",
    "expensive",
    "refund",
    "problem",
    "issue",
    "error",
    "difficult",
    "disappointed",
    "unhelpful"
]


class CustomerFeedbackSystem:

    def __init__(self):
        self.feedback_data = self.load_feedback()

    def load_feedback(self):
        if not os.path.exists(DATA_FILE):
            return pd.DataFrame(columns=COLUMNS)

        try:
            return pd.read_csv(DATA_FILE)
        except (OSError, pd.errors.EmptyDataError,
                pd.errors.ParserError):
            print("Could not read the feedback file.")
            return pd.DataFrame(columns=COLUMNS)

    def save_feedback(self):
        self.feedback_data.to_csv(DATA_FILE, index=False)

    def analyze_sentiment(self, feedback):
        score = TextBlob(feedback).sentiment.polarity

        if score > 0.1:
            sentiment = "Positive"
        elif score < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return sentiment, round(score, 3)

    def add_feedback(self):
        print("\n========== ADD CUSTOMER FEEDBACK ==========")

        customer = input("Enter customer name: ").strip()
        feedback = input("Enter customer feedback: ").strip()

        if not customer or not feedback:
            print("Customer name and feedback cannot be empty.")
            return

        sentiment, score = self.analyze_sentiment(feedback)

        new_record = pd.DataFrame([{
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Customer": customer,
            "Feedback": feedback,
            "Sentiment": sentiment,
            "Score": score
        }])

        self.feedback_data = pd.concat(
            [self.feedback_data, new_record],
            ignore_index=True
        )

        self.save_feedback()

        print("\nFeedback analyzed successfully!")
        print("Customer:", customer)
        print("Sentiment:", sentiment)
        print("Sentiment score:", score)

    def view_feedback(self):
        print("\n========== CUSTOMER FEEDBACK ==========")

        if self.feedback_data.empty:
            print("No customer feedback available.")
            return

        print(
            self.feedback_data[
                ["Customer", "Feedback", "Sentiment", "Score"]
            ].to_string(index=False)
        )

    def show_statistics(self):
        print("\n========== CUSTOMER SATISFACTION REPORT ==========")

        if self.feedback_data.empty:
            print("No feedback available for analysis.")
            return

        counts = (
            self.feedback_data["Sentiment"]
            .value_counts()
            .reindex(["Positive", "Negative", "Neutral"], fill_value=0)
        )

        total = len(self.feedback_data)

        print("Total feedback:", total)

        for sentiment, count in counts.items():
            percentage = (count / total) * 100
            print(
                f"{sentiment}: {count} reviews "
                f"({percentage:.1f}%)"
            )

        average_score = pd.to_numeric(
            self.feedback_data["Score"],
            errors="coerce"
        ).mean()

        print("Average sentiment score:", round(average_score, 3))

    def identify_complaints(self):
        print("\n========== COMMON CUSTOMER COMPLAINTS ==========")

        if self.feedback_data.empty:
            print("No feedback available.")
            return

        negative_reviews = self.feedback_data[
            self.feedback_data["Sentiment"] == "Negative"
        ]

        if negative_reviews.empty:
            print("No negative reviews found.")
            return

        keyword_counts = {}

        for review in negative_reviews["Feedback"].dropna():
            words = str(review).lower()

            for keyword in COMPLAINT_KEYWORDS:
                if keyword in words:
                    keyword_counts[keyword] = (
                        keyword_counts.get(keyword, 0) + 1
                    )

        if not keyword_counts:
            print("No matching complaint keywords found.")
            return

        sorted_keywords = sorted(
            keyword_counts.items(),
            key=lambda item: item[1],
            reverse=True
        )

        for keyword, count in sorted_keywords:
            print(f"{keyword}: {count} occurrence(s)")

        print("\nNote: These are keyword matches, not verified root causes.")

    def generate_chart(self):
        print("\n========== GENERATING SENTIMENT CHART ==========")

        if self.feedback_data.empty:
            print("Add feedback before generating a chart.")
            return

        counts = (
            self.feedback_data["Sentiment"]
            .value_counts()
            .reindex(["Positive", "Negative", "Neutral"], fill_value=0)
        )

        plt.figure(figsize=(8, 5))
        counts.plot(kind="bar")

        plt.title("Customer Feedback Sentiment Report")
        plt.xlabel("Sentiment")
        plt.ylabel("Number of Reviews")
        plt.xticks(rotation=0)
        plt.tight_layout()

        plt.savefig(CHART_FILE)
        print("Chart saved as:", CHART_FILE)

        plt.show()
        plt.close()

    def run(self):
        while True:
            print("\n==========================================")
            print("  AI CUSTOMER FEEDBACK INTELLIGENCE SYSTEM")
            print("==========================================")
            print("1. Add customer feedback")
            print("2. View all feedback")
            print("3. Customer satisfaction report")
            print("4. Identify common complaints")
            print("5. Generate sentiment chart")
            print("6. Exit")

            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                self.add_feedback()

            elif choice == "2":
                self.view_feedback()

            elif choice == "3":
                self.show_statistics()

            elif choice == "4":
                self.identify_complaints()

            elif choice == "5":
                self.generate_chart()

            elif choice == "6":
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = CustomerFeedbackSystem()
    app.run()