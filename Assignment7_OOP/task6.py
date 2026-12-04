class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(self)

    def __str__(self):
        return f'Product({self.name}, {self.price}, {self.category})'

    def __add__(self, other):
        return self.price + other.price


product1 = Product('Mouse', 500, 'Accessories')
product2 = Product('Keyboard', 800, 'Accessories')
print(product1)
print(product2)
print('Combined price:', product1 + product2)
