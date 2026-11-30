
from equipment import Equipment

# Create a sample item
item = Equipment("E001", "Dell Laptop")

item.display_details()

print("\nTesting name update:")
item.update_name("HP Laptop")
item.display_details()

print("\nTesting availability:")
item.update_availability(False)
item.display_details()
