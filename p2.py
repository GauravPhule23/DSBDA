import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
# data generation
np.random.seed(10)
data = {
'Student_ID': range(1, 51),
'Gender': np.random.choice(['Male', 'Female'], 50),
'Math_Score': np.random.normal(70, 15, 50),
'Science_Score': np.random.normal(65, 12, 50),
'English_Score': np.random.normal(75, 10, 50),
'Attendance_Percentage': np.random.normal(85, 5, 50),
'Study_Hours_per_Week': np.random.normal(15, 5, 50)
}
df = pd.DataFrame(data)
# making data dirty
df.loc[5, 'Math_Score'] = np.nan
df.loc[10, 'Science_Score'] = np.nan
df.loc[15, 'Attendance_Percentage'] = np.nan
df.loc[20, 'Gender'] = 'male'
df.loc[25, 'Math_Score'] = 200

print(df.isnull().sum())

# cleaning data
df['Math_Score'] = df['Math_Score'].fillna(df['Math_Score'].mean())
df['Science_Score'] = df['Science_Score'].fillna(df['Science_Score'].mean())
df['Attendance_Percentage'] = df['Attendance_Percentage'].fillna(df['Attendance_Percentage'].mean())

df['Gender'] = df['Gender'].str.capitalize()
Q1 = df['Math_Score'].quantile(0.25)
Q3 = df['Math_Score'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
df['Math_Score'] = np.where(df['Math_Score'] > upper_bound, upper_bound, df['Math_Score'])
df['Math_Score'] = np.where(df['Math_Score'] < lower_bound, lower_bound, df['Math_Score'])
df['Study_Hours_per_Week'] = df['Study_Hours_per_Week'].apply(lambda x: max(x, 0))
print(df['Study_Hours_per_Week'].skew())
df['Log_Study_Hours'] = np.log(df['Study_Hours_per_Week'] + 1)
print(df.head())  