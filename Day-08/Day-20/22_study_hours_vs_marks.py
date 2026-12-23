import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7],
    "Marks": [35, 40, 50, 60, 70, 80, 90]
}
df = pd.DataFrame(data)
plt.scatter(df["Study_Hours"],df["Marks"],color="blue")
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()