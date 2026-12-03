amount = input("Enter order amount: ")
if amount.isdecimal():
    order_amount = int(amount)
    if order_amount >= 2000:
        discount = 15
    elif order_amount >= 1500:
        discount = 10
    elif order_amount >= 1000:
        discount = 7
    else:
        discount = 0
    final_amount = order_amount - order_amount * discount / 100
    tax = final_amount * 0.05
    print("Discount:", discount, "%")
    print("Subtotal:", final_amount)
    print("Tax:", tax)
    print("Final total:", final_amount + tax)
else:
    print("Invalid input")
