import numpy as np
import sys
python_list = [10, 20, 30, 40, 50]
numpy_array = np.array([10, 20, 30, 40, 50])
list_memory = sys.getsizeof(python_list)
array_memory = numpy_array.nbytes
print("Python List Memory:", list_memory, "bytes")
print("NumPy Array Memory:", array_memory, "bytes")