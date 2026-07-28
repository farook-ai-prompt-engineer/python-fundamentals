import csv

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["name", "age", "city"])

    writer.writerow(["Farook", 20, "Thoothukudi"])

    writer.writerow(["Rahman", 22, "Chennai"])

print("CSV File உருவாக்கப்பட்டது.")
