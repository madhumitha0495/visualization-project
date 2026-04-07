import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data ={
   "Name": ["Madhu","Anisha","Khaja","Reshma","rakshitha"],
   "Math": [98, 90, 96, 89, 86 ],
   "Science": [100, 98, 96, 97, 90],
   "English": [97, 94, 92, 90, 87]
}

df = pd.DataFrame(data)
df['average'] = df[['Math','Science','English']].mean()

topper = df.loc[df['Average'].idxmax()]

subject_avg = df[['Math','Science','English']].mean()
weak_subject = subject_avg.idxmin()

print("📊 student date:\n",df)
print("\n🏆Topper:\n",topper)
print("\n📈 Weak Subject:",weak_subject)

plt.figure()
sns.barplot(x='Name',y= 'Average',data=df)
plt.title("students average marks")
plt.show()

df.set_index("Name")[['Math','Science','English']].plot(kind='bar')
plt.title("subject-wise marks")
plt.ylabel("Marks")
plt.show()

plt.figure()
sns.heatmap(df.set_index("Name"), annot=True)
plt.title("Marks heatmap")
plt.show()

plt.figure()
sns.histplot(df['Average'])
plt.title()("Average Marks Distribution")
plt.show()