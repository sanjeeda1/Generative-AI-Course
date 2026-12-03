products = ["Laptop", "Mobile", "Mouse", "Keyboard", "Shirt", "Shoes", "Watch", "Jeans"]
categories = ["Electronics", "Electronics", "Electronics", "Electronics", "Clothing", "Footwear", "Accessories", "Clothing"]
categories_set = set(categories)
print(categories_set)
categories_set.add("Furniture")
print(categories_set)
categories_set.add("Electronics")
print(categories_set)
print("Electronics" in categories_set)
print(len(categories_set))
