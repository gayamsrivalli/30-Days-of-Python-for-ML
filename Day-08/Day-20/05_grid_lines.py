import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]
plt.plot(x, y, marker="o")
plt.title("Line Plot with Grid")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.grid(True)
plt.show()