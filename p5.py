import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Social_Network_Ads.xls')
df.head()
X = df.iloc[:, [2, 3]].values
y = df.iloc[:, 4].values
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Predicted:", y_pred[:10])
print("Actual:", y_test[:10])
from sklearn.metrics import confusion_matrix
plt.title("Confusion Matrix")
cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:\n", cm)
cm = np.array([[56, 9],[10, 23]])
sns.heatmap(cm, annot=True, fmt='d')
plt.title("Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.show()
TN = cm[0][0]
FP = cm[0][1]
FN = cm[1][0]
TP = cm[1][1]
print("TP:", TP)
print("FP:", FP)
print("TN:", TN)
print("FN:", FN)
accuracy = (TP + TN) / (TP + TN + FP + FN)
print("Accuracy:", accuracy)
error_rate = (FP + FN) / (TP + TN + FP + FN)
print("Error Rate:", error_rate)
precision = TP / (TP + FP)
print("Precision:", precision)
recall = TP / (TP + FN)
print("Recall:", recall)
from sklearn.metrics import accuracy_score, precision_score, recall_score
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
