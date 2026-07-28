class Animal:

    def eat(self):
        print("உணவு சாப்பிடுகிறது.")

    def sleep(self):
        print("தூங்குகிறது.")


class Dog(Animal):
    pass


dog = Dog()

dog.eat()
dog.sleep()
