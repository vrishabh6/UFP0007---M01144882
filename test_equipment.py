
from equipment import Equipment, Laptop, ArduinoKit

# Test the parent class
item = Equipment("E001", "Dell Laptop")
item.display_details()

print("\nTesting name update:")
item.update_name("HP Laptop")
item.display_details()

print("\nTesting availability:")
item.update_availability(False)
item.display_details()

# Test the laptop class
print("\nTesting laptop:")
laptop = Laptop("L001", "Lab Laptop", "Dell")
laptop.display_details()

# Test the Arduino class
print("\nTesting Arduino kit:")
kit = ArduinoKit("A001", "Arduino Starter Kit", "Uno")
kit.display_details()
