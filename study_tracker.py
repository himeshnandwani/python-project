"""Weekly Study Time Tracker - menu-driven console application.

Each study session has three fields:
    day      : whole number 1-7 (1 = Monday)
    subject  : non-empty text
    minutes  : positive whole number
Sessions are stored in study_log.csv.
"""

import csv
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

CSV_FILE = "study_log.csv"
FIELDS = ["day", "subject", "minutes"]
DAY_NAMES = {1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}


class StudySession:
    """Represents one study session."""

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        return [self.day, self.subject, self.minutes]

    def __str__(self):
        return f"{DAY_NAMES[self.day]} (day {self.day}) | {self.subject:<12} | {self.minutes} min"


# ---------- input validation ----------
def read_day():
    try:
        day = int(input("Day (1=Mon ... 7=Sun): ").strip())
    except ValueError:
        print("Error: day must be a whole number from 1 to 7.")
        return None
    if not 1 <= day <= 7:
        print("Error: day must be between 1 and 7.")
        return None
    return day


def read_subject():
    subject = input("Subject: ").strip()
    if not subject or "," in subject:
        print("Error: subject must not be empty or contain a comma.")
        return None
    return subject


def read_minutes():
    try:
        minutes = int(input("Minutes studied: ").strip())
    except ValueError:
        print("Error: minutes must be a whole number (e.g. 45).")
        return None
    if minutes <= 0:
        print("Error: minutes must be a positive number.")
        return None
    return minutes


# ---------- CSV storage ----------
def save_session(session):
    """Append one session to the CSV, creating the file with a header if needed."""
    new_file = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0
    try:
        with open(CSV_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(FIELDS)
            writer.writerow(session.to_row())
    except OSError as e:
        print(f"Error: could not write to {CSV_FILE} ({e}).")
        return False
    return True


def load_sessions():
    """Return a list of StudySession objects, or None if the file cannot be read."""
    sessions = []
    try:
        with open(CSV_FILE, newline="") as f:
            for row in csv.DictReader(f):
                sessions.append(StudySession(int(row["day"]), row["subject"], int(row["minutes"])))
    except FileNotFoundError:
        print(f"Error: {CSV_FILE} not found. Add a session first to create it.")
        return None
    except (ValueError, KeyError):
        print(f"Error: {CSV_FILE} contains invalid or missing data.")
        return None
    return sessions


def load_dataframe():
    """Read the CSV with Pandas; return None (with a message) if unavailable."""
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print(f"Error: {CSV_FILE} not found. Add a session first to create it.")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: {CSV_FILE} is empty.")
        return None
    if df.empty:
        print("No sessions recorded yet.")
        return None
    return df


# ---------- menu actions ----------
def add_session():
    day = read_day()
    if day is None:
        return
    subject = read_subject()
    if subject is None:
        return
    minutes = read_minutes()
    if minutes is None:
        return
    session = StudySession(day, subject, minutes)
    if save_session(session):
        print("Saved:", session)


def view_sessions():
    sessions = load_sessions()
    if sessions is None:
        return
    if not sessions:
        print("No sessions recorded yet.")
        return
    print(f"\n--- Saved sessions ({len(sessions)}) ---")
    for i, s in enumerate(sessions, 1):
        print(f"{i:>2}. {s}")


def show_summary():
    df = load_dataframe()
    if df is None:
        return
    minutes = np.array(df["minutes"])
    print("\n--- Study Time Statistics (NumPy) ---")
    print(f"Total study time     : {minutes.sum()} minutes")
    print(f"Average per session  : {minutes.mean():.2f} minutes")
    print(f"Longest session      : {minutes.max()} minutes")
    print("\n--- Total minutes by subject (Pandas) ---")
    print(df.groupby("subject")["minutes"].sum().to_string())
    print("\n--- Total minutes by day (Pandas) ---")
    print(df.groupby("day")["minutes"].sum().sort_index().to_string())


def show_charts():
    df = load_dataframe()
    if df is None:
        return
    os.makedirs("charts", exist_ok=True)

    by_subject = df.groupby("subject")["minutes"].sum()
    plt.figure(figsize=(7, 4.5))
    plt.bar(by_subject.index, by_subject.values, color="#4C72B0")
    plt.title("Total Study Minutes by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Total minutes")
    plt.tight_layout()
    plt.savefig("charts/minutes_by_subject.png", dpi=150)

    by_day = df.groupby("day")["minutes"].sum().sort_index()
    plt.figure(figsize=(7, 4.5))
    plt.plot([DAY_NAMES[d] for d in by_day.index], by_day.values, marker="o", color="#DD8452")
    plt.title("Total Study Minutes by Day")
    plt.xlabel("Day of week")
    plt.ylabel("Total minutes")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("charts/minutes_by_day.png", dpi=150)

    print("Charts saved in the charts/ folder.")
    plt.show()


def print_menu():
    print("\n=== Weekly Study Time Tracker ===")
    print("1. Add a study session")
    print("2. View saved sessions")
    print("3. Show summary")
    print("4. Display charts")
    print("5. Exit")


def main():
    actions = {"1": add_session, "2": view_sessions, "3": show_summary, "4": show_charts}
    while True:
        print_menu()
        try:
            choice = input("Choose an option (1-5): ").strip()
        except EOFError:
            break
        if choice == "5":
            print("Goodbye! Keep studying.")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
