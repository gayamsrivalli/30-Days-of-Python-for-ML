class Student:
    def __init__(self,marks):
        self.__marks = marks
    def get_marks(self):
        return self.__marks
    def set_marks(self,marks):
        if marks >=0 or marks<=100:
            self.__marks = marks
        else:
            print("Invalid Marks")
s = Student(80)
print("Original marks:",s.get_marks())
s.set_marks(95)
print("Updated marks:",s.get_marks())

