import csv
from datetime import datetime


class CSVReader:

    def load(self, path):

        data = []

        with open(path) as file:

            reader = csv.DictReader(file)

            for row in reader:

                data.append({

                    "employee": row["employee"],
                    "project": row["project"],
                    "date": datetime.strptime(
                        row["date"],
                        "%Y-%m-%d"
                    ),
                    "hours": float(row["hours"]),
                    "overtime": row["overtime"] == "True"

                })

        return data