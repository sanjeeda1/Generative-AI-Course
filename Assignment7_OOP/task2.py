class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.__price = price
        self.category = category

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
        else:
            print('Price must be positive')

    def get_info(self):
        print(self.name, self.__price, self.category)

    def apply_discount(self, percent):
        return self.__price - self.__price * percent / 100


product = Product('Mouse', 500, 'Accessories')
print('Original price:', product.get_price())
product.set_price(600)
print('Updated price:', product.get_price())
product.set_price(-100)
print('Price after invalid update:', product.get_price())
