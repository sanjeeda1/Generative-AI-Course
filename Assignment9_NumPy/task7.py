import numpy as np

sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])
days = np.arange(1, 8)
average = np.mean(sales)
print('Total weekly sales:', np.sum(sales))
print('Average daily sales:', round(average, 2))
print('Highest sales day:', np.argmax(sales) + 1, 'Sales:', np.max(sales))
print('Lowest sales day:', np.argmin(sales) + 1, 'Sales:', np.min(sales))
print('Standard deviation:', round(np.std(sales), 2))
print('Days above average:', days[sales > average])
print('Sales above average:', sales[sales > average])
