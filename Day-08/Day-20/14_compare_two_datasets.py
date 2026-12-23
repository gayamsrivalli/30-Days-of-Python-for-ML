import matplotlib.pyplot as plt
months = [1, 2, 3, 4, 5]
python = [60, 70, 80, 75, 90]
java = [50, 65, 70, 85, 80]
plt.plot(months, python, color="blue", marker="o", label="Python")
plt.plot(months, java, color="red", marker="s", label="Java")
plt.title("Python vs Java Performance")
plt.xlabel("Months")
plt.ylabel("Marks")
plt.legend()
plt.grid(True)
plt.show()