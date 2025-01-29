import pandas as pd
import os
import matplotlib.pyplot as plt

file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv')
df = pd.read_csv(file_path)
print("First few rows of the DataFrame:")
print(df.head())
print("\nDataFrame Info:")
print(df.info())
print("\nStatistical Summary:")
print(df.describe())
grouped_data = df.groupby('Agency Name')['Payments Total'].sum()
plt.figure(figsize=(12, 6))
grouped_data.plot(kind='bar', color='skyblue')
plt.title('Total Payments by Agency')
plt.xlabel('Agency Name')
plt.ylabel('Total Payments')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()