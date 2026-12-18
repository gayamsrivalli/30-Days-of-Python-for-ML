import numpy as np
a = np.array([[1, 2, 3],
                [4, 5, 6]])
numbers = np.array([10, 20, 30])
result = a + numbers
print("Original Array:")
print(a)
print("Array to Add:", numbers)
print("After Broadcasting:")
print(result)