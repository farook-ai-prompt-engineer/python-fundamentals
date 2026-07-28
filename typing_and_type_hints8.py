from typing import Optional


class User:

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display(self) -> None:
        print(f"{self.name} - {self.age}")

    def nickname(self) -> Optional[str]:
        return None


user = User("Farook", 20)

user.display()
