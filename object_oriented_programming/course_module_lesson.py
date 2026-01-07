class Course:

    def __init__(self,course_name):

        self.course_name = course_name

    def display(self):

        print(self.course_name)

class Module(Course):

    def __init__(self, course_name,module):
        super().__init__(course_name)
        self.module = module

    def display(self):

        super().display()
        print(self.module)

class Lesson(Module):

    def __init__(self, course_name, module,lesson):
        super().__init__(course_name, module)
        self.lesson =lesson

    def display(self):
        super().display()
        print(self.lesson)

lesson_instance = Lesson("Python","OOP","Inheritance")
lesson_instance.display()
