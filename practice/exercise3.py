# Inheritance
class Vehicle:

    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def get_info(self):
        return f"Brand: {self.brand}, Model: {self.model}"

class Car(Vehicle):
    def __init__(self,brand, model, num_doors):
        super().__init__(brand,model)
        self.num_doors = num_doors
    
    def get_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Doors: {self.num_doors}"

class Bike(Vehicle):
    def __init__(self, bike_type):
        super().__init__(brand, model)
        self.bike_type = bike_type
    
    def get_info(self):
        return f"Brand: {self.brand}, Model: {self.model}, Type: {self.bike_type}"



car = Car("toyota", "corolla", 4)

print(car.get_info())

"""
✔ Parent class defines common features
✔ Child class defines additional features
✔ Child uses parent via super()
✔ Child can override parent methods
✔ Objects contain attributes from both parent + child"""