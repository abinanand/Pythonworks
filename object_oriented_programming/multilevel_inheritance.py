class Grandparent:

    def properties(self):

        print("1 acre land with a traditional house")

class Parent(Grandparent):

    def vehicle(self):

        print("A skoda superb")

class Child(Parent):

    def gadgets(self):

        print("Iphone and macbook pro")

child_instance = Child()
child_instance.gadgets()
child_instance.properties()
child_instance.vehicle()
