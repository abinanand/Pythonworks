class Animal:

    def __init__(self,name):

        self.name = name
    

class Dog(Animal):

    def __init__(self, name):
        super().__init__(name)

    def sound(self):
        print(self.name,"Bow-Bow")

class Cat(Animal):

    def __init__(self, name):
        super().__init__(name)

    def sound(self):
        print(self.name,"Meow")


dog_instance = Dog("Rotv")
Cat_instance = Cat("persian")

dog_instance.sound()
Cat_instance.sound()

    
        
