class Mobile:

    def __init__(self,title,price,brand,features):

        self.title = title
        self.price = price
        self.brand = brand
        self.features = features

    def display(self):

        print(self.title,self.price,self.brand,self.features)

mobile_instance1 = Mobile("Iphone 13",60000,"Apple","256GB")
mobile_instance2 = Mobile("S24",90000,"Samsung","128GB")
mobile_instance3 = Mobile("Vivo X300","95000","Vivo","1TB")

mobile_instance1.display()
mobile_instance2.display()
mobile_instance3.display()

    


        

