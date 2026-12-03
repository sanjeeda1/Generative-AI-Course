orders = [1200, 2500, 800, 1750, 3000]
total_revenue = 0
discount_count = 0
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
    total_revenue += final_amount
    if discount > 0:
        discount_count += 1
    print(order_amount, "->", discount, "% ->", final_amount)
print("Total revenue:", total_revenue)
print("Discounted orders:", discount_count)
