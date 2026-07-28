class Student:

    school = "Government Higher Secondary School"

    def __init__(self, name):
        self.name = name


student1 = Student("Farook")
student2 = Student("Rahman")

print(student1.school)
print(student2.school)
