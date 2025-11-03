class Vehicle:
    def __init__(self, wheels):
        self.wheels = wheels

class Car(Vehicle):
    def no_of_wheels(self):
        return "There are " + self.wheels + " wheels in a car."
class Bike(Vehicle):
    def no_of_wheels(self):
        return "There are " + self.wheels + " wheels in a bike."
    
car1 = Car("4")
bike1 = Bike("2")
print(car1.no_of_wheels())
print(bike1.no_of_wheels())

        