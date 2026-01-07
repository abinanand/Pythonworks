"""
Inheritance

    Mechanism of child class accessing properties and attributes of parent class
"""

#Syntax:

class Parent:

    def vehicle(self):
    
        print("Royal Enfield")
class Child(Parent):        

    def mobile(self):

        print("Google Pixel")

child_instance = Child()
child_instance.mobile()
child_instance.vehicle()







