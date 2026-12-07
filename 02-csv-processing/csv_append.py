import csv

with open("Employee.csv", "a", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([106, "Sneha", "HR", 60000])

print("Employee added successfully.")