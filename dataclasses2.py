from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int


student = Student("Farook", 20)

print(student.name)
print(student.age)
