from dataclasses import dataclass
from dataclasses import field


@dataclass
class Student:
    name: str
    marks: list[int] = field(default_factory=list)


student = Student("Farook")

print(student)
