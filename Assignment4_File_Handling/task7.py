prices = {'Mouse': 500, 'Keyboard': 800, 'Monitor': 7000,
          'Pendrive': 400, 'Camera': 5000}
discount = float(input('Enter discount percentage: '))
if 0 <= discount <= 100:
    total = 0
    with open('discount_report.txt', 'w') as file:
        file.write('Product | Original Price | Discounted Price\n')
        for product, price in prices.items():
            discounted_price = price - price * discount / 100
            total += discounted_price
            file.write(f'{product} | {price} | {discounted_price:.2f}\n')
        file.write(f'\nTotal Items: {len(prices)}\n')
        file.write(f'Average Discounted Price: {total / len(prices):.2f}\n')
    with open('discount_report.txt', 'r') as file:
        print(file.read())
else:
    print('Discount must be between 0 and 100.')
