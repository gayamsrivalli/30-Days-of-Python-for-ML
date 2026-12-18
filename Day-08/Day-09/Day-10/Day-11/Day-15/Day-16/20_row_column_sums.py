import numpy as np
a = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])
row_sum = np.sum(a, axis=1)
column_sum = np.sum(a, axis=0)
print("Matrix:")
print(a)
print("Row-wise Sum:", row_sum)
print("Column-wise Sum:", column_sum)