"""
method overloading (not supported in python)
        same method name, different number of parameters with in a class

method overriding

"""
#method overloading
class Calculator:

    def add(self,num1,num2):
        print(num1+num2)

    def add(self,num1,num2,num3):
        print(num1+num2+num3)

    def add(self,num1,num2,num3,num4):
        print(num1,num2,num3,num4)

cal_instance=Calculator()

cal_instance.add(100,200)  # error num3,num4 is missing
cal_instance.add(100,200,200)
cal_instance.add(100,200,300,400)

