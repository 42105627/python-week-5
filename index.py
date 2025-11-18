# Polymorphism Challenge - Different move() behaviors 

class Animal:
    def move(self):
        pass  # Abstract method to be overridden

class Dog(Animal):
    def move(self):
        return "Running on four legs!"
    
class Bird(Animal):
    def move(self):
        return "Flying through the sky!"
    
class Fish(Animal):
    def move(self):
        return "Swimming in the water!"
    
class Snake(Animal):
    def move(self):
        return "Slithering on the ground!"
    
class Kangaroo(Animal):
    def move(self):
        return "Hopping on two legs!"

# Let's test our polymorphic animals!
def demonstrate_movement(animals):
    print("=== Animal Movement Demonstration ===")
    for animal in animals:
        print(f"{animal.__class__.__name__}: {animal.move()}")
    print()

# Create instances of different animals
animals = [
    Dog(),
    Bird(), 
    Fish(),
    Snake(),
    Kangaroo()
]

# Demonstrate polymorphism in action
demonstrate_movement(animals)

# Bonus: Using the same method with different objects
print("=== Individual Movements ===")
my_pet = Dog()
print(f"My pet dog: {my_pet.move()}")

wild_bird = Bird()
print(f"A wild bird: {wild_bird.move()}")

# Additional challenge: Vehicles with move()
print("\n=== Vehicle Movement Demonstration ===")

class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "Driving on the road!"

class Plane(Vehicle):
    def move(self):
        return "Flying through the air!"

class Boat(Vehicle):
    def move(self):
        return "Sailing on the water!"

class Bicycle(Vehicle):
    def move(self):
        return "Pedaling on the path!"

# Test vehicles
vehicles = [Car(), Plane(), Boat(), Bicycle()]
for vehicle in vehicles:
    print(f"{vehicle.__class__.__name__}: {vehicle.move()}")