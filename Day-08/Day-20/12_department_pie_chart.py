import matplotlib.pyplot as plt
departments = ["CSE", "ECE", "AIML", "IT"]
students = [40, 25, 20, 15]
plt.pie(students,labels=departments,autopct = "%1.1f%%")
plt.title("Department-wise Student Percentages")
plt.legend()
plt.show()