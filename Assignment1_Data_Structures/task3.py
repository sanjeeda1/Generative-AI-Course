price_dict = {"Laptop": 45000, "Mobile": 15000, "Mouse": 500, "Keyboard": 1000, "Shirt": 800, "Shoes": 1500}
price_dict["Watch"] = 2000
price_dict["Laptop"] = 42000
product_name = "Mouse"
if product_name in price_dict:
    del price_dict[product_name]
else:
    print("Product not found")
print(price_dict)
print("Average price:", round(sum(price_dict.values()) / len(price_dict), 2))
print("Maximum:", max(price_dict, key=price_dict.get))
print("Minimum:", min(price_dict, key=price_dict.get))
