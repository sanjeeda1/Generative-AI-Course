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


class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, name):
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                return
        print('Product not found')

    def get_total_value(self):
        return sum(product.price for product in self.products)

    def show_all_products(self):
        for product in self.products:
            product.get_info()


class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory()

    def add_new_product(self):
        name = input('Enter product name: ')
        price = float(input('Enter product price: '))
        category = input('Enter category: ')
        self.inventory.add_product(Product(name, price, category))

    def show_summary(self):
        print('Store:', self.store_name)
        print('Total items:', len(self.inventory.products))
        print('Total value:', self.inventory.get_total_value())


store = Store('Electronics Store')
for i in range(3):
    store.add_new_product()
store.inventory.show_all_products()
store.show_summary()
print('Combined price:', store.inventory.products[0] + store.inventory.products[1])
store.inventory.remove_product(store.inventory.products[2].name)
print('After removing a product:')
store.show_summary()
