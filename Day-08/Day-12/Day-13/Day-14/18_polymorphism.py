class animal:
    def sound(self):
        print("Animal souunds")
class dog:
    def sound(self):
        print("Bow bow")
class cat:
    def sound(self):
        print("Meow meow")
a = [animal(),dog(),cat()]
for a1 in a:
    a1.sound()