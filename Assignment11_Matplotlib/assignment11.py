import matplotlib.pyplot as plt

# Data derived from Kaggle Sample Sales Data, full years 2003 and 2004.
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
sales_2003 = [129753.6,140836.19,174504.9,201609.55,192673.11,168082.56,187731.88,197809.3,263973.36,568290.97,1029837.66,261876.46]
sales_2004 = [316577.42,311419.53,205733.73,206148.12,273438.39,286674.22,327144.09,461501.27,320750.91,552924.25,1089048.01,372802.66]
categories = ['Classic Cars','Motorcycles','Planes','Ships','Trains','Trucks and Buses','Vintage Cars']
category_2003 = [1484785.29,370895.58,272257.6,244821.09,72802.29,420429.93,650987.76]
category_2004 = [1762257.09,560545.23,502671.8,341437.97,116523.85,529302.89,911423.77]
# First 40 transaction rows from 2004, in source order.
quantity = [41,37,23,28,34,45,36,23,41,46,42,41,20,35,29,34,32,21,34,37,47,48,40,26,30,32,23,47,22,44,40,22,47,39,34,45,20,40,26,34]
transaction_sales = [4708.44,3965.66,2333.12,3188.64,3676.76,4177.35,4099.68,2597.39,4394.38,4358.04,4396.14,7737.93,1451,6075.3,6463.23,6120.34,7680.64,4905.39,8014.82,7136.19,10172.7,11623.7,6000.4,3003,3944.7,5691.84,3009.09,5422.39,2852.08,5756.52,4472,2904.44,6484.59,3757.26,4043.96,5566.5,3176,2756.8,1329.9,6123.4]

def finish(filename):
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.show()
    plt.close()

# Task 1: Line plot
plt.figure(figsize=(9, 5))
plt.plot(months, sales_2004, marker='o')
plt.title('Monthly Sales Trend - 2004')
plt.xlabel('Month')
plt.ylabel('Sales (dataset units)')
finish('task1_line.png')

# Task 2: Scatter plot
plt.figure()
plt.scatter(quantity, transaction_sales)
plt.title('Quantity vs Sales - 2004 (40 transactions)')
plt.xlabel('Quantity ordered')
plt.ylabel('Sales (dataset units)')
finish('task2_scatter.png')

# Task 3: Vertical and horizontal bar plots
plt.figure(figsize=(9, 5))
plt.bar(categories, category_2004)
plt.xticks(rotation=35, ha='right')
plt.title('Sales by Product Category - 2004')
plt.xlabel('Product category')
plt.ylabel('Sales (dataset units)')
finish('task3_vertical.png')
plt.figure(figsize=(9, 5))
plt.barh(categories, category_2004)
plt.title('Sales by Product Category - 2004')
plt.xlabel('Sales (dataset units)')
plt.ylabel('Product category')
finish('task3_horizontal.png')

# Task 4: Multiple bar plot
x = list(range(len(months)))
width = 0.4
plt.figure(figsize=(10, 5))
plt.bar([i-width/2 for i in x], sales_2003, width, label='2003')
plt.bar([i+width/2 for i in x], sales_2004, width, label='2004')
plt.xticks(x, months)
plt.title('Monthly Sales Comparison: 2003 vs 2004')
plt.xlabel('Month')
plt.ylabel('Sales (dataset units)')
plt.legend()
finish('task4_multiple.png')

# Task 5: Stacked bar chart
plt.figure(figsize=(9, 5))
plt.bar(categories, category_2003, label='2003')
plt.bar(categories, category_2004, bottom=category_2003, label='2004')
plt.xticks(rotation=35, ha='right')
plt.title('Combined Sales by Category and Year')
plt.xlabel('Product category')
plt.ylabel('Sales (dataset units)')
plt.legend()
finish('task5_stacked.png')

# Task 6: Histogram of numeric sales values
plt.figure()
plt.hist(transaction_sales, bins=8)
plt.title('Transaction Sales Distribution - 2004 (40 transactions)')
plt.xlabel('Sales (dataset units)')
plt.ylabel('Frequency')
finish('task6_histogram.png')

# Task 7: Pie chart
plt.figure(figsize=(9, 6))
plt.pie(category_2004, labels=categories, autopct='%1.1f%%')
plt.title('Share of Dataset Sales by Category - 2004')
finish('task7_pie.png')
