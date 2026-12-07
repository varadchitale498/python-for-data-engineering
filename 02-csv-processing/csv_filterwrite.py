import csv

with open("Employee.csv", "r", newline="") as f:
    with open("high_salary.csv", "w", newline="") as output:

        reader = csv.reader(f)
        writer = csv.writer(output)

        header = next(reader)
        writer.writerow(header)

        for row in reader:
            salary = int(row[3])

            if salary > 50000:
                writer.writerow(row)

print("Filtered data saved successfully.")