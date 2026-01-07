class person:

    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender

    @property                     #@peoperty is a decorator      
    def get_age(self):
        print(self.age)

    @property
    def get_gender(self):
        print(self.gender)


class_instance = person("Abin",28,"male")
class_instance.get_age              # no need of (), because of @property
class_instance.get_gender
        