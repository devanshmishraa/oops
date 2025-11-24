class Phone:
    def __init__(self, price, brand, camera):
        print("inside the constructor")
        self.price = price
        self.__brand = brand
        self.camera = camera

    def buy(self):
        print("Buying a phone")
    
class SmartPhone(Phone):
    def buy(self):
        print("Buying a smartphone")

smt1 = SmartPhone(50000,"Apple",16)

print(smt1.buy())