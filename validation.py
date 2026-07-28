class Student:

    def __init__(self, age):
        self.__age = age

    def set_age(self, age):

        if age >= 0:
            self.__age = age

    def get_age(self):
        return self.__age


student = Student(20)

student.set_age(-5)

print(student.get_age())
