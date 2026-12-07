import csv

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow(["id", "name", "marks"])
    writer.writerow([101, "Amit", 85])
    writer.writerow([102, "Rahul", 90])
    writer.writerow([103, "Neha", 95])

print("CSV file created successfully.")