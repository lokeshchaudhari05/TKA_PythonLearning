"""
Polymorphism :
    Polymorphism means "Many Forms".

    It allows the same method or function to behave
    differently depending on the object.


"""

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

class Cow:
    def sound(self):
        print("Cow moos")


# Creating objects
dog = Dog()
cat = Cat()
cow = Cow()

# Calling the same method on different objects
dog.sound()
cat.sound()
cow.sound()
