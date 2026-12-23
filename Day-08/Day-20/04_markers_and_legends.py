import matplotlib.pyplot as plt
x = [1,2,3,4,5]
python = [60,70,80,75,90]
java = [50,65,70,85,80]
plt.plot(x,python,color = "blue",marker = "o",label="Python")
plt.plot(x,java,color="red",marker="s",label="Java")
plt.title("Subject Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.legend()
plt.show()
