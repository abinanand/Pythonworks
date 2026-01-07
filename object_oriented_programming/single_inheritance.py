class Person:
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display(self):

        print(f"Name is {self.name} Age is {self.age} gender is {self.gender}")

class Student(Person):

    def __init__(self, name, age, gender,roll,course):
        super().__init__(name, age, gender)
        self.roll = roll
        self.course = course
    
    def display(self):
        super().display()
        print(self.roll,self.course)

student_instance = Student("Abin",28,"Male","123","Data Science")
student_instance.display()
              

