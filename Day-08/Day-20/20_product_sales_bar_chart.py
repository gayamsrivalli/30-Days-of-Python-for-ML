import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Headphones"],
    "Sales": [50, 80, 40, 100]
}
df = pd.DataFrame(data)
plt.bar(df["Product"],df["Sales"],color="orange")
plt.title("Product Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.grid(True)
plt.show()