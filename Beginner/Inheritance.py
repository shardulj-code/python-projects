# Single Inheritance
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog(Animal):
    def speak(self):
        return f"{self.name} barks."

dog = Dog("Rex")
print(dog.speak())  # Rex barks.

# Multiple Inheritance
class Flyer:
    def fly(self):
        return "Can fly."

class Swimmer:
    def swim(self):
        return "Can swim."

class Duck(Flyer, Swimmer):
    pass

duck = Duck()
print(duck.fly())   # Can fly.
print(duck.swim())  # Can swim.

# Multilevel Inheritance
class Grandparent:
    def __init__(self, family_name):
        self.family_name = family_name

    def family_identity(self):
        return f"Family: {self.family_name}"

class Parent(Grandparent):
    def __init__(self, family_name, parent_name):
        # super()
        super().__init__(family_name)  # call Grandparent.__init__
        self.parent_name = parent_name

    def identity(self):
        return f"{super().family_identity()}, Parent: {self.parent_name}"

class Child(Parent):
    def __init__(self, family_name, parent_name, child_name):
        super().__init__(family_name, parent_name)  # call Parent.__init__
        self.child_name = child_name

    def identity(self):
        # super() calls Parent.identity()
        return f"{super().identity()}, Child: {self.child_name}"

child = Child("Patel", "Amit", "Neha")
print(child.identity())
# Family: Patel, Parent: Amit, Child: Neha