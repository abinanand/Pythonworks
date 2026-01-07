"""
Method_overriding

Child clas changes the behaviour of method that gets from parent class

"""

class Vehicle:

    def __init__(self,brand,title):

        self.brand = brand
        self.title = title

    def move(self):
        print(self.title,"is moving")

class Car(Vehicle):
    def __init__(self, brand, title):
        super().__init__(brand, title)

class Ship(Vehicle):
    def __init__(self, brand, title):
        super().__init__(brand, title)

    def move(self):
        print(self.title,"is sailing")

car_instance = Car("Toyota","Camry")
ship_instance = Ship("Mitsubishi","Titanic")
car_instance.move()
ship_instance.move()