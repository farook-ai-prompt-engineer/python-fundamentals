import csv

rows = [["Laptop", 10], ["Mouse", 25], ["Keyboard", 15]]

with open("products.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["product", "quantity"])

    writer.writerows(rows)
