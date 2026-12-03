with open('products.txt', 'w') as file:
    for i in range(3):
        print('Enter Product', i + 1)
        name = input('Enter product name: ')
        price = float(input('Enter product price: '))
        file.write(f'{name} | {price}\n')
with open('products.txt', 'r') as file:
    for line in file:
        name, price = line.strip().rsplit(' | ', 1)
        print('Product:', name, '| Price:', price)
