products = ["Laptop", "Mobile", "Mouse", "Keyboard", "Shirt", "Shoes"]
sample_product = ("Laptop", 45000, "Electronics")
print(products[1], products[-1])
products.append("Watch")
products.append("Jeans")
print(products)
temp = list(sample_product)
temp[1] = 42000
sample_product = tuple(temp)
print(sample_product)
