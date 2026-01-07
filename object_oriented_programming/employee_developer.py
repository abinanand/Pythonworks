class Employee:

    def __init__(self,id,department,salary):

        self.id = id
        self.department = department
        self.salary = salary

    def display(self):

        print(f"Employee id {self.id} from department {self.department} has salary of {self.salary}")

class Developer(Employee):

    def __init__(self, id, department, salary,programming_language,framework):
        super().__init__(id, department, salary)

        self.programming_language = programming_language
        self.framework = framework

    def display(self):
        super().display()
        print(self.programming_language,self.framework)

developer_instance = Developer(369,"Data Science",65000,"Python","NumPy")
developer_instance.display()

        