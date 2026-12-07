import csv

with open("students.csv", "w", newline="") as f:

    columns = ["id", "name", "marks"]

    writer = csv.DictWriter(f, fieldnames=columns)

    writer.writeheader()

    writer.writerow({
        "id": 101,
        "name": "Amit",
        "marks": 85
    })

    writer.writerow({
        "id": 102,
        "name": "Rahul",
        "marks": 90
    })