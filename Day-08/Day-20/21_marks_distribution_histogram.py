import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Marks": [45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95]
}
df = pd.DataFrame(data)
plt.hist(df["Marks"],bins=5,color="yellow",edgecolor="black")
plt.title("Marks distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()