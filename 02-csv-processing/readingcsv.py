import csv

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)

    for row in reader:
        print(row)