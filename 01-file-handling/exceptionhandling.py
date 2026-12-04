valid = 0
invalid = 0
total_salary = 0

try:
    with open("employee.txt", "r") as f:
        for line in f:
            try:
                name, salary = line.strip().split(",")
                salary = int(salary)

                valid += 1
                total_salary += salary

            except ValueError:
                invalid += 1

    print("Valid records:", valid)
    print("Invalid records:", invalid)

    if valid > 0:
        print("Average salary:", total_salary / valid)
    else:
        print("No valid records found.")

except FileNotFoundError:
    print("Employee file not found.")