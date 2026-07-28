class Vehicle:

    def start(self):
        print("வாகனம் தொடங்கப்பட்டது.")


class Car(Vehicle):
    pass


car = Car()

car.start()
