class Animal:

    def sound(self):
        print("ஒரு சத்தம்")


class Dog(Animal):

    def sound(self):
        print("லொள் லொள்")


class Cat(Animal):

    def sound(self):
        print("மியாவ்")


dog = Dog()
cat = Cat()

dog.sound()
cat.sound()
