new_sales = [5000, 2500, 1700]
with open('sales_data.txt', 'a') as file:
    for sale in new_sales:
        file.write(str(sale) + '\n')
with open('sales_data.txt', 'r') as file:
    print(file.read())
with open('sales_data.txt', 'r') as file:
    print('Total number of lines:', len(file.readlines()))
