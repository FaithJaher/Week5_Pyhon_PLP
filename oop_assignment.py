# Assignment 1
class Dancer:
    def __init__(self, name, style, experience_level):
        self.name = name
        self.style = style
        self.__experience_level = experience_level  # encapsulated

    def introduce(self):
        print(f"Hi, I'm {self.name}, and I dance {self.style} style!")

    def perform_dance(self):
        print(f"{self.name} performs a {self.style} dance move!")

    # Encapsulated getter and setter
    def get_experience_level(self):
        return self.__experience_level

    def set_experience_level(self, level):
        self.__experience_level = level


# Derived class (Inheritance)
class BalletDancer(Dancer):
    def __init__(self, name, experience_level, shoe_type):
        super().__init__(name, "Ballet", experience_level)
        self.shoe_type = shoe_type

    def perform_dance(self):
        print(f"{self.name} gracefully performs a pirouette wearing {self.shoe_type} shoes!")


# Creating objects
dancer1 = Dancer("Alex", "Hip-Hop", "Intermediate")
dancer2 = BalletDancer("Luna", "Advanced", "Pointe")

# Using methods
dancer1.introduce()
dancer1.perform_dance()
print("Experience:", dancer1.get_experience_level())

dancer2.introduce()
dancer2.perform_dance()
print("Experience:", dancer2.get_experience_level())

# Assignment 2
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Polymorphic behavior
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
