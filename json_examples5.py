import json

student = {"name": "Farook", "age": 20}

with open("student.json", "w", encoding="utf-8") as file:

    json.dump(student, file, indent=4)
