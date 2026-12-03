sales = []
with open('sales_data.txt', 'r') as file:
    for line in file:
        sales.append(int(line.strip()))
if sales:
    print('Total Sales:', sum(sales))
    print('Highest Sale:', max(sales))
    print('Lowest Sale:', min(sales))
    print('Average Sale:', round(sum(sales) / len(sales), 2))
else:
    print('No sales records available.')
