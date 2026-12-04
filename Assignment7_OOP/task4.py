class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(self.name, self.price, self.category)


class Laptop(Product):
    def get_info(self):
        print(f'Laptop: {self.name} | Price: {self.price} | Category: {self.category}')


class Mobile(Product):
    def get_info(self):
        print(f'Mobile: {self.name} ({self.category}) costs {self.price}')


products = [Laptop('Dell', 45000, 'Electronics'), Mobile('Samsung', 15000, 'Electronics')]
for product in products:
    product.get_info()
