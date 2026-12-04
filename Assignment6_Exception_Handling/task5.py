cart = []
while True:
    value = input("Enter product price (q to quit): ")
    if value.lower() == "q":
        break
    try:
        price = float(value)
        if price < 0:
            raise ValueError("Negative price not allowed")
        cart.append(price)
    except ValueError as e:
        print("Error:", e)
    else:
        print("Product added successfully.")
print("\n----- Shopping Cart Summary -----")
print("Total Items:", len(cart))
print("Total Bill:", round(sum(cart), 2))
