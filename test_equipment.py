from equipment import Equipment, Laptop, ArduinoKit

# Test the parent class
equipment = Equipment("E001", "Lab Equipment")

assert equipment.get_equipment_id() == "E001"
assert equipment.get_name() == "Lab Equipment"
assert equipment.is_available() == True

print("Test 1 passed: Equipment creation")

# Test updating the name
assert equipment.update_name("New Equipment") == True
assert equipment.get_name() == "New Equipment"

print("Test 2 passed: Name update")

# Test an empty name
assert equipment.update_name("") == False
assert equipment.get_name() == "New Equipment"

print("Test 3 passed: Empty name validation")

# Test borrowing
assert equipment.update_availability(False) == True
assert equipment.is_available() == False

print("Test 4 passed: Borrowing status")

# Test returning
assert equipment.update_availability(True) == True
assert equipment.is_available() == True

print("Test 5 passed: Returning status")

# Test invalid availability
assert equipment.update_availability("Yes") == False
assert equipment.is_available() == True

print("Test 6 passed: Availability validation")

# Test the Laptop class
laptop = Laptop("L001", "Dell Laptop", "Dell")

assert laptop.get_brand() == "Dell"
assert isinstance(laptop, Equipment)

print("Test 7 passed: Laptop class and inheritance")

# Test the ArduinoKit class
arduino = ArduinoKit("A001", "Arduino Kit", "Uno")

assert arduino.get_board_type() == "Uno"
assert isinstance(arduino, Equipment)

print("Test 8 passed: Arduino class and inheritance")

print("\nAll 8 tests passed successfully.")