import json

student = {"name": "Farook", "age": 20, "city": "Thoothukudi"}

json_data = json.dumps(student)

print(json_data)
print(type(json_data))
