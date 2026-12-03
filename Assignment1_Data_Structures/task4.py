products = ["Laptop", "Mobile", "Mouse", "Keyboard", "Shirt", "Shoes", "Watch", "Jeans"]
price_dict = {"Laptop": 42000, "Mobile": 15000, "Mouse": 500, "Keyboard": 1000, "Shirt": 800, "Shoes": 1500, "Watch": 2000, "Jeans": 1200}
categories = ["Electronics", "Electronics", "Electronics", "Electronics", "Clothing", "Footwear", "Accessories", "Clothing"]
catalog = []
for i in range(len(products)):
    catalog.append((products[i], price_dict[products[i]], categories[i]))
print(catalog)
category_to_products = {}
for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product)
print(category_to_products)
max_category = ""
max_count = 0
for category in category_to_products:
    if len(category_to_products[category]) > max_count:
        max_count = len(category_to_products[category])
        max_category = category
print(max_category, category_to_products[max_category])
