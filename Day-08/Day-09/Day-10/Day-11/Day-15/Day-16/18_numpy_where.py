import numpy as np
a = np.array([3,25,6,79,0,12,54])
result = np.where(a>30)
print(a[result])