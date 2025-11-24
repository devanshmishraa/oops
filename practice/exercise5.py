# Polymorphism

class Bird:

    def sound(self):
        return "Chirp"

class Dog:

    def sound(self):
        return "Woof"

class Cat:

    def sound(self):
        return "Meow"

def make_sound(animal):
    print(animal.sound())

make_sound(Dog())