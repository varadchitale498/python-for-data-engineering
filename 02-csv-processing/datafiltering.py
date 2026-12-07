import csv

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        name = row[1]
        salary = int(row[3])

        if salary > 50000:
            print(name, salary)