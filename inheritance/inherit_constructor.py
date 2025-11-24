# Inherit constructor

class Phone:
    def __init__(self, price, brand, camera):
        print("inside the constructor")
        self.price = price
        self.brand = brand
        self.camera = camera

class SmartPhone(Phone):
    pass

smt1 = SmartPhone(50000,"Apple",16)

print(smt1.price)

#if child class doesn't have a constructor it can inherit from parent class