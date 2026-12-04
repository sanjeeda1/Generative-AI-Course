import numpy as np

array1 = np.arange(1, 11)
array2 = np.arange(1, 10).reshape(3, 3)
array3 = np.array([10, 20, 30, 40, 50])

print('1D array:', array1, 'Shape:', array1.shape, 'Data type:', array1.dtype)
print('2D array:', array2, 'Shape:', array2.shape, 'Data type:', array2.dtype)
print('List array:', array3, 'Shape:', array3.shape, 'Data type:', array3.dtype)
