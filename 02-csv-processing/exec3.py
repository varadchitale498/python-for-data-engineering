import csv

count = 0
total_salary = 0

with open("Employee.csv", "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)

    for row in reader:
        count += 1
        total_salary += int(row[3])

if count > 0:
    average = total_salary / count

    print("Total employees:", count)
    print("Total salary:", total_salary)
    print("Average salary:", average)
else:
    print("No employee records found.")