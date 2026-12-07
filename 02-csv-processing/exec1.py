import csv

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)

    next(reader)

    for row in reader:
        print(row[1], row[2])