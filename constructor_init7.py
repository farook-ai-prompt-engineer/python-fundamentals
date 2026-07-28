class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"வணக்கம், நான் {self.name}")


student = Student("Farook")

student.introduce()
