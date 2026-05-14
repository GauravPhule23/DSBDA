import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

titanic = pd.read_csv('Titanic.csv')
titanic.head()


titanic.info()
titanic.describe()
print(titanic.columns)



plt.figure(figsize=(10,6))
sns.histplot(titanic['Fare'], bins=30, kde=True, color='skyblue')
plt.title('Distribution of Titanic Ticket Prices (Fare)', fontsize=16)
plt.xlabel('Fare')
plt.ylabel('Number of Passengers')
plt.show()




plt.figure(figsize=(10,6))
sns.boxplot(x='Pclass', y='Fare', hue='Survived', data=titanic)
plt.title('Fare by Passenger Class and Survival', fontsize=16)
plt.xlabel('Passenger Class')
plt.ylabel('Fare')
plt.show()





