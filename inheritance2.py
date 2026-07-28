class Animal:

    def sound(self):
        print("ஒரு சத்தம்.")


class Dog(Animal):

    def sound(self):
        super().sound()
        print("லொள் லொள்")


dog = Dog()

dog.sound()
