import csv

data = [
    [101, "Amit", 85],
    [102, "Rahul", 90],
    [103, "Neha", 95]
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["id", "name", "marks"])
    writer.writerows(data)