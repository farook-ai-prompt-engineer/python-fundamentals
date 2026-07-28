from abc import ABC
from abc import abstractmethod


class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):

    def sound(self):
        print("லொள் லொள்")


dog = Dog()

dog.sound()
