class Student:

    def __init__(self, name):
        self.__name = name

    def show(self):
        print(self.__name)


student = Student("Farook")

student.show()
