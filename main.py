
from equipment import Laptop, ArduinoKit

equipment_list = []


def add_equipment():
    print("\nAdd new equipment")
    print("1. Laptop")
    print("2. Arduino Kit")

    equipment_type = input("Choose equipment type: ")

    if equipment_type not in ["1", "2"]:
        print("Invalid equipment type.")
        return

    equipment_id = input("Enter equipment ID: ").strip()
    name = input("Enter equipment name: ").strip()

    if equipment_id == "" or name == "":
        print("ID and name cannot be empty.")
        return

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:
            print("This equipment ID already exists.")
            return

    if equipment_type == "1":
        brand = input("Enter laptop brand: ").strip()

        if brand == "":
            print("Brand cannot be empty.")
            return

        item = Laptop(equipment_id, name, brand)

    else:
        board = input("Enter Arduino board type: ").strip()

        if board == "":
            print("Board type cannot be empty.")
            return

        item = ArduinoKit(equipment_id, name, board)

    equipment_list.append(item)
    print("Equipment added successfully.")


# Show all registered equipment
def view_equipment():
    print("\nLab equipment list")

    if len(equipment_list) == 0:
        print("No equipment has been added yet.")
        return

    for item in equipment_list:
        print("------------------------------")
        item.display_details()

    print("------------------------------")
    print("Total equipment:", len(equipment_list))



def search_equipment():
    search_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == search_id:
            print("\nEquipment found:")
            item.display_details()
            return

    print("Equipment not found.")

def update_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:
            new_name = input("Enter new equipment name: ").strip()

            if new_name == "":
                print("Name cannot be empty.")
                return

            item.update_name(new_name)
            print("Equipment updated successfully.")
            return

    print("Equipment not found.")
def borrow_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:

            if not item.is_available():
                print("This equipment is already borrowed.")
                return

            item.update_availability(False)
            print("Equipment borrowed successfully.")
            return
def borrow_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:

            if not item.is_available():
                print("This equipment is already borrowed.")
                return

            item.update_availability(False)
            print("Equipment borrowed successfully.")
            return

def borrow_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:

            if not item.is_available():
                print("This equipment is already borrowed.")
                return

            item.update_availability(False)
            print("Equipment borrowed successfully.")
            return

    print("Equipment not found.")
def return_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:

            if item.is_available():
                print("This equipment is not borrowed.")
                return

            item.update_availability(True)
            print("Equipment returned successfully.")
            return

    print("Equipment not found.")        
def show_menu():
    print("\n==============================")
    print("  LAB EQUIPMENT LOAN SYSTEM")
    print("==============================")
    print("1. Add equipment")
    print("2. View equipment")
    print("3. Search equipment")
    print("4. Update equipment")
    print("5. Borrow equipment")
    print("6. Return equipment")
    print("7. View overdue loans")
    print("8. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_equipment()
            input("\nPress Enter to return to the menu...")

        elif choice == "2":
            view_equipment()
            input("\nPress Enter to return to the menu...")

        elif choice == "3":
            search_equipment()
            input("\nPress Enter to return to the menu...")

        elif choice == "8":
            print("Thank you for using the system.")
            break

        elif choice == "4":
            update_equipment()
            input("\nPress Enter to return to the menu...")
        elif choice == "5":
            borrow_equipment()
            input("\nPress Enter to return to the menu...")
        elif choice == "6":
            return_equipment()
            input("\nPress Enter to return to the menu...")
        elif choice == "7":
            print("This option is not ready yet.")    

        else:
            print("Invalid choice. Please try again.")

main()
