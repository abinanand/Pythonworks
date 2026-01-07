class Framework:

    name:str
    language:str
    architecture:str

    def set_framework(self,name,language,architecture):
        self.name=name
        self.language=language
        self.architecture=architecture

    def display(self):

        print(self.name,self.language,self.architecture)

django = Framework()
asp = Framework()

django.set_framework("Django","Python","mvc")
asp.set_framework("ASP.net","c#","mvt")

django.display()
asp.display()