class Student:
    college = "ABC College"
    def __init__(self,name):
        self.name = name
    def display(self):
        print("Name:",self.name)
    @classmethod
    def show_college(cls):
        print("College:",cls.college)
    @staticmethod
    def greet():
        print("Welcome Students")
s = Student("sri")
s.display()
Student.show_college()
Student.greet()