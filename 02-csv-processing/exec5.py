import csv

department_salary = {}

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        department = row[2]
        salary = int(row[3])

        if department in department_salary:
            department_salary[department] += salary
        else:
            department_salary[department] = salary

for department, salary in department_salary.items():
    print(department, ":", salary)