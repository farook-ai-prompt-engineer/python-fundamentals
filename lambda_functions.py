employees = [
    {"name": "Farook", "age": 25},
    {"name": "Rahman", "age": 20},
    {"name": "Ali", "age": 30},
]

result = sorted(employees, key=lambda employee: employee["age"])

print(result)
