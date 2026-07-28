class Person:

    def __init__(self, name):
        self.name = name


class Employee(Person):
    pass


employee = Employee("Farook")

print(employee.name)
