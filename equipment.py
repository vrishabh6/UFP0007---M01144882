
class Equipment:
    def __init__(self, equipment_id, name):
        self.__equipment_id = equipment_id
        self.__name = name
        self.__available = True

    def get_equipment_id(self):
        return self.__equipment_id

    def get_name(self):
        return self.__name

    def is_available(self):
        return self.__available

    def update_name(self, new_name):
        if new_name.strip() != "":
            self.__name = new_name
            return True
        return False

    def update_availability(self, status):
        if isinstance(status, bool):
            self.__available = status
            return True
        return False

    def display_details(self):
        print("Equipment ID:", self.__equipment_id)
        print("Name:", self.__name)

        if self.__available:
            print("Status: Available")
        else:
            print("Status: Borrowed")




# Parent class for lab equipment
class Equipment:
    def __init__(self, equipment_id, name):
        self.__equipment_id = equipment_id
        self.__name = name
        self.__available = True

    def get_equipment_id(self):
        return self.__equipment_id

    def get_name(self):
        return self.__name

    def is_available(self):
        return self.__available

    def update_name(self, new_name):
        if new_name.strip() != "":
            self.__name = new_name
            return True
        return False

    def update_availability(self, status):
        if isinstance(status, bool):
            self.__available = status
            return True
        return False

    def display_details(self):
        print("Equipment ID:", self.__equipment_id)
        print("Name:", self.__name)

        if self.__available:
            print("Status: Available")
        else:
            print("Status: Borrowed")


# Laptop equipment
class Laptop(Equipment):
    def __init__(self, equipment_id, name, brand):
        super().__init__(equipment_id, name)
        self.__brand = brand

    def get_brand(self):
        return self.__brand

    def display_details(self):
        super().display_details()
        print("Type: Laptop")
        print("Brand:", self.__brand)



class ArduinoKit(Equipment):
    def __init__(self, equipment_id, name, board_type):
        super().__init__(equipment_id, name)
        self.__board_type = board_type

    def get_board_type(self):
        return self.__board_type

    def display_details(self):
        super().display_details()
        print("Type: Arduino Kit")
        print("Board:", self.__board_type)
