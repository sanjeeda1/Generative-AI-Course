class Product:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_info(self):
        print(self.name, self.price, self.category)


class ElectronicProduct(Product):
    def __init__(self, name, price, category, warranty_years):
        super().__init__(name, price, category)
        self.warranty_years = warranty_years

    def get_info(self):
        super().get_info()
        print('Warranty years:', self.warranty_years)


product = ElectronicProduct('Laptop', 45000, 'Electronics', 2)
product.get_info()
