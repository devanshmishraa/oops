# mini project inheritance

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}"


class Employee(Person):
    def __init__(self,name, age, salary):
        super().__init__(name,age)
        self.salary = salary

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Salary: {self.salary}"

emp = Employee("jane doe", 25, 95000)
print(emp.get_info())