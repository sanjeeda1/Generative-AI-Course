import pandas as pd

# Task 1: Pandas Series Basics
print('\nTask 1: Pandas Series Basics')
marks = pd.Series([78, 85, 90, 66, 72])
print('Values:', marks.values)
print('Index:', marks.index)
print('Data type:', marks.dtype)
print('First element:', marks.iloc[0])
print('Last two elements:\n', marks.iloc[-2:])

# Task 2: Mathematical Operations on Series
print('\nTask 2: Mathematical Operations on Series')
print('Add 5:\n', marks + 5)
print('Subtract 2:\n', marks - 2)
print('Multiply by 1.05:\n', marks * 1.05)
print('Divide by 2:\n', marks / 2)

# Task 3: Python Functionalities on Series
print('\nTask 3: Python Functionalities on Series')
print('Maximum:', marks.max())
print('Minimum:', marks.min())
print('Sum:', marks.sum())
print('Mean:', marks.mean())
passed = marks.apply(lambda mark: mark >= 70)
print('Passed (True/False):\n', passed)
print('Students passed:', passed.sum())

# Task 4: Create a DataFrame
print('\nTask 4: Create a DataFrame')
students = pd.DataFrame({
    'Name': ['Amit', 'Neha', 'Rahul', 'Sneha', 'Pooja'],
    'Marks': [78, 85, 90, 66, 72],
    'Subject': ['Math', 'Math', 'Science', 'Science', 'Math']
})
print('First 3 rows:\n', students.head(3))
print('Last 2 rows:\n', students.tail(2))
print('Shape:', students.shape)
print('Column names:', students.columns.tolist())

# Task 5: Important DataFrame Functions
print('\nTask 5: Important DataFrame Functions')
students.info()
print('Description:\n', students.describe())
print('Head:\n', students.head())
print('Tail:\n', students.tail())
sorted_students = students.sort_values('Marks', ascending=False)
print('Sorted students:\n', sorted_students)
print('Reset index:\n', sorted_students.reset_index(drop=True))

# Task 6: Filtering and Conditional Selection
print('\nTask 6: Filtering and Conditional Selection')
print('Marks above 75:\n', students[students['Marks'] > 75])
print('Math students:\n', students[students['Subject'] == 'Math'])
print('Above average:\n', students[students['Marks'] > students['Marks'].mean()])
print('Failed students:\n', students[students['Marks'] < 70])

# Task 7: Grouping and Basic Analysis
print('\nTask 7: Grouping and Basic Analysis')
print('Average marks per subject:\n', students.groupby('Subject')['Marks'].mean())
print('Student count per subject:\n', students.groupby('Subject').size())
print('Maximum marks per subject:\n', students.groupby('Subject')['Marks'].max())

# Task 8: Pandas Plotting
print('\nTask 8: Pandas Plotting')
bar = students.plot(x='Name', y='Marks', kind='bar', title='Student Marks', legend=False)
bar.figure.savefig('student_marks_bar.png', bbox_inches='tight')
line = students.plot(x='Name', y='Marks', kind='line', title='Marks Trend', legend=False)
line.figure.savefig('student_marks_line.png', bbox_inches='tight')
hist = students[['Marks']].plot(kind='hist', title='Distribution of Marks', bins=5)
hist.figure.savefig('student_marks_histogram.png', bbox_inches='tight')

# Task 9: Mini Use Case - Sales Data Analysis
print('\nTask 9: Sales Data Analysis')
sales = pd.DataFrame({
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'],
    'Revenue': [1200, 1500, 900, 2000, 1800]
})
average_revenue = sales['Revenue'].mean()
print('Total revenue:', sales['Revenue'].sum())
print('Average daily revenue:', average_revenue)
print('Day with highest revenue:', sales.loc[sales['Revenue'].idxmax(), 'Day'])
print('Days above average:\n', sales[sales['Revenue'] > average_revenue])
revenue_plot = sales.plot(x='Day', y='Revenue', kind='bar', title='Revenue by Day', legend=False)
revenue_plot.figure.savefig('sales_revenue.png', bbox_inches='tight')
print('Four charts saved as PNG files.')
