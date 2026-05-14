import pandas as pd
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data"
col_names = ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"]
iris = pd.read_csv(url, names=col_names)
iris.head()




iris.info()



import seaborn as sns
import matplotlib.pyplot as plt
iris_features = iris.drop("species", axis=1)
iris_features.hist(bins=15, figsize=(12, 8), color='skyblue', edgecolor='black')
plt.suptitle("Histograms of Iris Features", fontsize=16)
plt.show()


for i, col in enumerate(iris_features.columns):
  plt.subplot(2, 2, i+1)
  sns.boxplot(y=iris[col], color="lightgreen")
  plt.title(f"Boxplot of {col}")
plt.tight_layout()
plt.show()



iris_features = iris.drop("species", axis=1)
outliers = {}
for col in iris_features.columns:
  Q1 = iris[col].quantile(0.25)
  Q3 = iris[col].quantile(0.75)
  IQR = Q3 - Q1
  lower_bound = Q1 - 1.5 * IQR
  upper_bound = Q3 + 1.5 * IQR
  outlier_values = iris[(iris[col] < lower_bound) | (iris[col] > upper_bound)][col]
  outliers[col] = outlier_values.values
for feature, values in outliers.items():
  print(f"Outliers in {feature}: {values}\n")





plt.figure(figsize=(12,8))
for i, col in enumerate(iris_features.columns):
  plt.subplot(2, 2, i+1)
  sns.boxplot(y=iris[col], color="lightgreen")
  sns.stripplot(y=iris[col], color="red", alpha=0.5, jitter=True) # Highlight individual points (outliers)
  plt.title(f"Boxplot of {col} with Outliers")
plt.tight_layout()
plt.show()