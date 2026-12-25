import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.countplot(data=df,x="class")
plt.title("Passanger Count by Class")
plt.show()