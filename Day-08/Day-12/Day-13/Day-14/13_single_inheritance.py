class parent:
    def show(self):
        print("This is the parent class")
class child(parent):
    def display(self):
        print("This is the child class")
c = child()
c.show()
c.display()
