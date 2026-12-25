import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.countplot(data=df,x="class")
plt.title("Passenger Count by Class")
plt.savefig("passenger_class.png")
plt.show()