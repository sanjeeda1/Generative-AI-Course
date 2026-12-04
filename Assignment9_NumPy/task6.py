import numpy as np

marks = np.array([78, 85, 90, 66, 72, 88, 95, 60])
print('Sorted marks:', np.sort(marks))
print('25th percentile:', np.percentile(marks, 25))
print('50th percentile:', np.percentile(marks, 50))
print('75th percentile:', np.percentile(marks, 75))
print('Students above average:', np.count_nonzero(marks > np.mean(marks)))
