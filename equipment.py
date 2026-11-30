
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
