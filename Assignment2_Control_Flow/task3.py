orders = []
while True:
    print("1. Add order | 2. Show orders | q. Quit")
    choice = input("Choice: ")
    if choice == "q":
        break
    elif choice == "1":
        amount = input("Order amount: ")
        if not amount.isdecimal():
            print("Invalid amount")
            continue
        orders.append(int(amount))
    elif choice == "2":
        total = 0
        for order_amount in orders:
            if order_amount >= 2000:
                discount = 15
            elif order_amount >= 1500:
                discount = 10
            elif order_amount >= 1000:
                discount = 7
            else:
                discount = 0
            final_amount = order_amount - order_amount * discount / 100
            total += final_amount
            print(order_amount, "->", discount, "% ->", final_amount)
        print("Total revenue:", total)
    else:
        print("Invalid choice")
        continue
