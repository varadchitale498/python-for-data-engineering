import csv

max_salary = 0
employee_name = ""

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        salary = int(row[3])

        if salary > max_salary:
            max_salary = salary
            employee_name = row[1]

print("Highest paid employee:", employee_name)
print("Highest salary:", max_salary)