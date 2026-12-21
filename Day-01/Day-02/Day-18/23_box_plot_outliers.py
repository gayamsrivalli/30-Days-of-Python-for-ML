import pandas as pd
import matplotlib.pyplot as plt
data = pd.Series([10, 20, 30, 40, 50, 60, 70, 200])
data.plot(kind="box")
plt.title("Outlier Detection")
plt.ylabel("Values")
plt.show()