import csv

with open("Employee.csv", "r", newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        print(row)