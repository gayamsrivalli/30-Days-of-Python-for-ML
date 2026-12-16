class Circle():
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return round(3.14*self.radius*self.radius,2)
c = Circle(5)
print("Area:",c.area())