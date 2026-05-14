import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt




titanic = pd.read_csv('Titanic.csv')
titanic.head()



print(titanic.columns)



plt.figure(figsize=(10,6))
sns.boxplot(x='Sex', y='Age', hue='Survived', data=titanic, palette='Set2')
plt.title('Distribution of Age by Gender and Survival', fontsize=16)
plt.xlabel('Gender')
plt.ylabel('Age')
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.show()





plt.figure(figsize=(10,6))
sns.boxplot(x='Sex', y='Age', hue='Survived', data=titanic, palette='Set2')
sns.stripplot(x='Sex', y='Age', hue='Survived', data=titanic, dodge=True, color='gray', alpha=0.4)
plt.title('Age Distribution by Gender and Survival (with data points)', fontsize=16)
plt.xlabel('Gender')
plt.ylabel('Age')
plt.legend(title='Survived', labels=['No', 'Yes'])
plt.show()








