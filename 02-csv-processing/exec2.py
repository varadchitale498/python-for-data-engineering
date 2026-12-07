import csv

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        if row[2] == "IT":
            print(row)