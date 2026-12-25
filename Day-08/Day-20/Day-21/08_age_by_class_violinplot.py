import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.violinplot(data=df,x="age",y="class")
plt.title("Age Distribution by Passenger Class")
plt.show()