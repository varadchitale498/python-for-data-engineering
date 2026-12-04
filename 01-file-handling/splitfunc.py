with open("employees.txt", "r") as f:
    for line in f:
        name, salary = line.strip().split(",")
        salary = int(salary)

        if salary > 50000:
            print(name, salary)