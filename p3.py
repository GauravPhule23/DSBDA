import pandas as pd
df = pd.read_csv(r"Student_performance_data_.csv")
df.head()
grouped = df.groupby('Gender')
def stats_summary(data, category_name):
  print(f"\nStatistics for {category_name}:")
  print("\nMean:\n", data.mean(numeric_only=True))
  print("\nStandard Deviation:\n", data.std(numeric_only=True))
  print("\nPercentiles:\n", data.quantile([0.25, 0.5, 0.75]))

for name, group in grouped:
  stats_summary(group, name)