class Dog:
    
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
    # __str__ method will be called when wwhen we do print(object) or str(object)
        return f"Dog(name={self.name}, age={self.age})"

    def bark(self):
        print("woof")
    
    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}"

d1 = Dog("raju",5)
print(d1)
d1.bark()
print(d1.get_info())

