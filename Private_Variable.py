class Student:

    def __init__(self, name):
        self.__name = name


student = Student("Farook")

print(student.__name)
