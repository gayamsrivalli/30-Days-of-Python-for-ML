import matplotlib.pyplot as plt
students = ["A", "B", "C", "D", "E"]
marks = [85, 90, 75, 95, 80]
plt.bar(students,marks,color='orange')
plt.title("Students Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()