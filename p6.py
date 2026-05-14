import pandas as pd
import numpy as np
df = pd.read_csv("Iris.csv")
print(df.head())

X = df.iloc[:, :-1].values # features
y = df.iloc[:, -1].values # target labels

class NaiveBayes:
  def fit(self, X, y):
    self.classes = np.unique(y)
    self.mean = {}
    self.var = {}
    self.priors = {}
    for c in self.classes:
      X_c = X[y == c]
      self.mean[c] = X_c.mean(axis=0)
      self.var[c] = X_c.var(axis=0)
      self.priors[c] = X_c.shape[0] / X.shape[0]
  def gaussian_pdf(self, x, mean, var):
    eps = 1e-6 # small value to prevent division by zero
    coeff = 1 / np.sqrt(2 * np.pi * var + eps)
    exponent = np.exp(-(x - mean) ** 2 / (2 * var + eps))
    return coeff * exponent
  def predict(self, X):
    y_pred = []
    for x in X:
      posteriors = []
      for c in self.classes:
        prior = np.log(self.priors[c])
        likelihood = np.sum(np.log(self.gaussian_pdf(x, self.mean[c], self.var[c])))
        posterior = prior + likelihood
        posteriors.append(posterior)
      y_pred.append(self.classes[np.argmax(posteriors)])
    return np.array(y_pred)
    
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
# Train Naive Bayes
nb = NaiveBayes()
nb.fit(X_train, y_train)
y_pred = nb.predict(X_test)

from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score
# Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=nb.classes)
print("Confusion Matrix:\n", cm)
# Extract TP, FP, TN, FN for each class (one-vs-all)
for i, c in enumerate(nb.classes):
  TP = cm[i, i]
  FP = cm[:, i].sum() - TP
  FN = cm[i, :].sum() - TP
  TN = cm.sum() - (TP + FP + FN)
  print(f"\nClass: {c}")
  print(f"TP={TP}, FP={FP}, TN={TN}, FN={FN}")
  print(f"Accuracy={(TP + TN)/cm.sum():.4f}")
  print(f"Error Rate={(FP + FN)/cm.sum():.4f}")
  print(f"Precision={TP/(TP+FP) if (TP+FP)>0 else 0:.4f}")
  print(f"Recall={TP/(TP+FN) if (TP+FN)>0 else 0:.4f}")
