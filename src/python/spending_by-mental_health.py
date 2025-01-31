import pandas as pd
import os
import matplotlib.pyplot as plt

df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
mental_health_data = df[df['Agency Name'] == 'MENTAL HEALTH']
grouped_data = mental_health_data.groupby('Category Description')['Payments Total'].sum()
plt.figure(figsize=(12, 6))
grouped_data.plot(kind='bar', color='purple')
plt.title('Total Payments by Category in MENTAL HEALTH Agency')
plt.xlabel('Category')
plt.ylabel('Total Payments')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

