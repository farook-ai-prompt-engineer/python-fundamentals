from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int = 18


student = Student("Farook")

print(student)
