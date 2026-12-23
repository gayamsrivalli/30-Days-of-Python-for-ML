import matplotlib.pyplot as plt
months = [1, 2, 3, 4, 5]
sales = [100, 150, 120, 180, 200]
expenses = [60, 80, 70, 90, 100]
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(months, sales, color="blue")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.subplot(1, 2, 2)
plt.plot(months, expenses, color="red")
plt.title("Monthly Expenses")
plt.xlabel("Months")
plt.ylabel("Expenses")
plt.suptitle("Business Performance Report", fontsize=16)
plt.tight_layout()
plt.show()