# Frame representation using Python classes and dictionaries

class Frame:
    def __init__(self, name, parent=None):
        self.name = name
        self.slots = {}
        self.parent = parent  # For inheritance

    def set_slot(self, slot_name, value):
        self.slots[slot_name] = value

    def get_slot(self, slot_name):
        # If slot exists in current frame
        if slot_name in self.slots:
            return self.slots[slot_name]
        # If slot not found, check parent (inheritance)
        elif self.parent:
            return self.parent.get_slot(slot_name)
        else:
            return None

# Example: Animal Frame
animal = Frame("Animal")
animal.set_slot("type", "Living Being")
animal.set_slot("can_move", True)

# Dog Frame inherits from Animal
dog = Frame("Dog", parent=animal)
dog.set_slot("sound", "Bark")
dog.set_slot("legs", 4)

# Specific Instance: MyDog
my_dog = Frame("MyDog", parent=dog)
my_dog.set_slot("name", "Buddy")
my_dog.set_slot("color", "Brown")

# Query the frames
print("My Dog's Name:", my_dog.get_slot("name"))
print("My Dog's Color:", my_dog.get_slot("color"))
print("My Dog's Sound:", my_dog.get_slot("sound"))   # Inherited from Dog
print("Can My Dog Move?:", my_dog.get_slot("can_move"))  # Inherited from Animal
print("Type of My Dog:", my_dog.get_slot("type"))    # Inherited from Animal
