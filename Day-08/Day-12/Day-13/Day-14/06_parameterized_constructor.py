class Product:
    def __init__(self,name,price,quality):
        self.name = name
        self.price = price
        self.quality = quality
    def display(self):
        print("Product:",self.name)
        print("Price:",self.price)
        print("Quality:",self.quality)
p = Product("Laptop",50000,2)
p.display()