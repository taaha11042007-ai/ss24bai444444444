class Drink:

    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True


    @property
    def price(self):
        return self.__price


    def toggle_available(self):
        self.is_available = not self.is_available


    def get_status(self):

        if self.is_available:
            return "Đang bán"

        return "Ngừng bán"