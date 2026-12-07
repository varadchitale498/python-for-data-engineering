import csv

with open("Employee.csv", "r", newline="") as f:
    with open("updated_salary.csv", "w", newline="") as output:

        reader = csv.DictReader(f)

        columns = [
            "id", "name", "department",
            "salary", "updated_salary"
        ]

        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()

        for row in reader:
            salary = int(row["salary"])

            row["updated_salary"] = round(salary * 1.10, 2)

            writer.writerow(row)

print("Salary transformation completed.")