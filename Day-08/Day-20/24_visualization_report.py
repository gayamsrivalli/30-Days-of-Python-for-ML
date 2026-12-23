import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [10000, 12000, 15000, 18000, 20000],
    "Students": [40, 45, 50, 55, 60],
    "Marks": [45, 55, 65, 75, 85]
}
df = pd.DataFrame(data)
plt.figure(figsize=(12, 8))
# Line plot
plt.subplot(2, 2, 1)
plt.plot(df["Month"], df["Sales"], marker="o")
plt.title("Monthly Sales")
# Bar chart
plt.subplot(2, 2, 2)
plt.bar(df["Month"], df["Students"])
plt.title("Monthly Students")
# Histogram
plt.subplot(2, 2, 3)
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Marks Distribution")
# Scatter plot
plt.subplot(2, 2, 4)
plt.scatter(df["Students"], df["Marks"])
plt.title("Students vs Marks")
plt.suptitle("Data Visualization Report", fontsize=16)
plt.tight_layout()
plt.savefig("visualization_report.png")
plt.show()