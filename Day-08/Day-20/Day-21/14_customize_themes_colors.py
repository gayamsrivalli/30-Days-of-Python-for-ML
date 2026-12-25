import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("titanic")
sns.set_theme(style="whitegrid",palette="Set2")
sns.barplot(data=df,x="class",y="fare")
plt.title("Average Fare by Passenger Class")
plt.xlabel("Passenger Class")
plt.ylabel("Average Fare")
plt.show()