with open('sales_data.txt', 'r') as file:
    print('Using read():', file.read())
with open('sales_data.txt', 'r') as file:
    print('Using readline():', file.readline().strip())
with open('sales_data.txt', 'r') as file:
    lines = file.readlines()
sales = []
for line in lines:
    sales.append(int(line.strip()))
print('Using readlines():', sales)
