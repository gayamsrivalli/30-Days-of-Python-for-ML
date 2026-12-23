import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 40, 50]
plt.figure(figsize=(8, 5))
plt.plot(x, y)
plt.title("Customized Figure Size")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.show()