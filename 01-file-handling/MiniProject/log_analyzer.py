info = 0
warning = 0
error = 0
total = 0

try:
    with open("server.log", "r") as f:
        with open("errors.txt", "w") as e:
            for line in f:
                total += 1

                if line.startswith("INFO"):
                    info += 1

                elif line.startswith("WARNING"):
                    warning += 1

                elif line.startswith("ERROR"):
                    error += 1
                    e.write(line)

    if total > 0:
        error_percentage = (error / total) * 100
    else:
        error_percentage = 0

    with open("report.txt", "w") as r:
        r.write("SERVER LOG ANALYSIS REPORT\n\n")
        r.write(f"Total logs: {total}\n")
        r.write(f"INFO: {info}\n")
        r.write(f"WARNING: {warning}\n")
        r.write(f"ERROR: {error}\n")
        r.write(f"Error percentage: {error_percentage:.1f}%\n")

    print("Log analysis completed successfully.")
    print("errors.txt and report.txt generated.")

except FileNotFoundError:
    print("Error: Log file not found.")