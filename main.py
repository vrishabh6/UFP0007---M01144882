
from equipment import Laptop, ArduinoKit
from datetime import date, timedelta

equipment_list = []
loan_list = []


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

            borrower = input("Enter borrower name: ").strip()

            if borrower == "":
                print("Borrower name cannot be empty.")
                return

            loan_date = date.today()
            due_date = loan_date + timedelta(days=7)

            loan = {
                "equipment_id": equipment_id,
                "borrower": borrower,
                "loan_date": loan_date,
                "due_date": due_date,
                "returned": False
            }

            loan_list.append(loan)
            item.update_availability(False)

            print("Equipment borrowed successfully.")
            print("Borrower:", borrower)
            print("Loan date:", loan_date)
            print("Due date:", due_date)
            return

    print("Equipment not found.")
def return_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

    for item in equipment_list:
        if item.get_equipment_id() == equipment_id:

            if item.is_available():
                print("This equipment is not borrowed.")
                return

            for loan in loan_list:
                if loan["equipment_id"] == equipment_id:
                    if not loan["returned"]:
                        loan["returned"] = True
                        loan["return_date"] = date.today()
                        break

            item.update_availability(True)
            print("Equipment returned successfully.")
            print("Return date:", date.today())
            return
    print("Equipment not found.")

def view_overdue_loans():
    print("\nOverdue loans")
    found = False

    for loan in loan_list:
        if not loan["returned"] and loan["due_date"] < date.today():
            days_overdue = (date.today() - loan["due_date"]).days

            print("------------------------------")
            print("Equipment ID:", loan["equipment_id"])
            print("Borrower:", loan["borrower"])
            print("Due date:", loan["due_date"])
            print("Days overdue:", days_overdue)

            found = True

    if not found:
        print("No overdue loans found.")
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
        elif choice == "2":
            view_equipment()
        elif choice == "3":
            search_equipment()
        elif choice == "4":
            update_equipment()
        elif choice == "5":
            borrow_equipment()
        elif choice == "6":
            return_equipment()
        elif choice == "7":
            view_overdue_loans()
        elif choice == "8":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please try again.")

        input("\nPress Enter to return to the menu...")


main()
