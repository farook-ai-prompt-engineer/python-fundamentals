import json

json_data = '{"name":"Farook","age":20}'

student = json.loads(json_data)

print(student)

print(type(student))
