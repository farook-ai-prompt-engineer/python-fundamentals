import csv

with open("employees.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["name", "department"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerow({"name": "Farook", "department": "DevOps"})

    writer.writerow({"name": "Ali", "department": "AI"})
