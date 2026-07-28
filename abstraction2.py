from abc import ABC
from abc import abstractmethod


class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


animal = Animal()
