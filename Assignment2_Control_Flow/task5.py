daily = [200, 150, 0, 400, 50, -1, 300]
total_sales = 0
for sales in daily:
    if sales == -1:
        print("Corrupted data found")
        break
    if sales == 0:
        continue
    if sales > 0:
        total_sales += sales
        print("Running total:", total_sales)
print("Final total:", total_sales)
