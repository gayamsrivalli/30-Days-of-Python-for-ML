import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]
plt.plot(x, y, color="green", marker="o")
plt.title("Saved Line Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.savefig("my_plot.png")
plt.show()