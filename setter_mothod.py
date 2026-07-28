class Student:

    def __init__(self, name):
        self.__name = name

    def set_name(self, name):
        self.__name = name

    def get_name(self):
        return self.__name


student = Student("Farook")

student.set_name("Rahman")

print(student.get_name())
