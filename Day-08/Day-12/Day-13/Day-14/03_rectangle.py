class Rectangle:
    def __init__(self,breadth,height):
        self.breadth = breadth
        self.height = height
    def area(self):
        return self.breadth*self.height
    def perimeter(self):
        return 2*(self.breadth+self.height)
r = Rectangle(10,20)
print("Area:",r.area())
print("Perimeter:",r.perimeter())