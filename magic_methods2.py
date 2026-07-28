class Student:

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student(name='{self.name}')"


student = Student("Farook")

print(repr(student))
