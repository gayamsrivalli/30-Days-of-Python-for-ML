import numpy as np
import pandas as pd
arr = np.array([
    [85,20],
    [89,21],
    [96,19]
])
df = pd.DataFrame(arr,columns = ("Marks","Age"))
print(df)