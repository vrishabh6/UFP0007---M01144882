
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

        if choice == "8":
            print("Thank you for using the system.")
            break

        elif choice in ["1", "2", "3", "4", "5", "6", "7"]:
            print("This option is not ready yet.")

        else:
            print("Invalid choice. Please try again.")


main()
