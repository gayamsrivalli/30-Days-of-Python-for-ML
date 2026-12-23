import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Marks": [45, 50, 55, 60, 65, 70, 75, 80, 85, 150]
}
df = pd.DataFrame(data)
plt.boxplot(df["Marks"])
plt.title("Student Marks  - Outliners Detection")
plt.ylabel("Marks")
plt.show()