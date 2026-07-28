import csv

with open("build_report.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["build_id", "status"])

    writer.writerow([101, "SUCCESS"])

    writer.writerow([102, "FAILED"])

print("Build Report உருவாக்கப்பட்டது.")
