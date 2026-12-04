class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(self.name, self.price, self.category)

    def apply_discount(self, percent):
        return self.price - self.price * percent / 100


product1 = Product('Laptop', 45000, 'Electronics')
product2 = Product('Mouse', 500, 'Accessories')
product1.get_info()
product2.get_info()
print('Discounted price:', product1.apply_discount(10))
