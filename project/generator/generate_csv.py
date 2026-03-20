import csv
import random
from datetime import datetime, timedelta
import os


employees = [
    "John Smith",
    "Anna Brown",
    "Michael Lee",
    "Sara Wilson",
    "David Clark",
    "Emma Taylor"
]

projects = [
    "PRJ-100",
    "PRJ-200",
    "PRJ-300"
]


def generate_csv(rows=1000):

    os.makedirs("data", exist_ok=True)

    start_date = datetime(2026, 1, 1)

    with open("data/messages.csv", "w", newline="") as f:

        writer = csv.writer(f)

        writer.writerow([
            "employee",
            "project",
            "date",
            "hours",
            "overtime"
        ])

        for i in range(rows):

            employee = random.choice(employees)
            project = random.choice(projects)

            date = start_date + timedelta(days=random.randint(0, 60))

            hours = random.randint(4, 12)

            overtime = hours > 8

            writer.writerow([
                employee,
                project,
                date.strftime("%Y-%m-%d"),
                hours,
                overtime
            ])

    print(f"CSV generated with {rows} rows")


if __name__ == "__main__":
    generate_csv()