"""
Object Oriented Programming (oops)
        => converting real world entities into program using object and class
        => Programming style where we structure the program using object and class

    Class = Design, Template or plan for creating object
            * class will be having Attributes and methods

    Object = real world entitiy

constructor

* it's a normal method
* Initialize instance variable
* will be having special name __init__()
* Automatically invoked during object creation

    


"""

class Car:

    name:str
    brand:str
    price:int
    color:str

    def set_car(self,name,brand,price,color):

        self.name = name
        self.brand = brand
        self.price = price
        self.color = color

    def display(self):

        print("Vehicle name is ",self.name)
        print("Vehicle brand is ",self.brand)
        print("price = ",self.price)
        print("Vehicle color",self.color)

car_instance1 = Car()
car_instance2 = Car()

car_instance1.set_car("IGNIS","Suzuki",590000,"White")
car_instance2.set_car("VIRTUS","VOLKSWAGEN",800000,"Grey")

car_instance2.display()
car_instance1.display()



 





