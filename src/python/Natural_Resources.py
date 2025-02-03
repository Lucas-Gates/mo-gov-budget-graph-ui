import pandas as pd
import os 
import matplotlib.pyplot as plt

df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
transportation_data = df[df['Agency Name'] == 'NATURAL RESOURCES']
grouped_data = transportation_data.groupby('Category Description')['Payments Total'].sum()
plt.figure(figsize=(12, 6))
grouped_data.plot(kind='bar', color='Red')
plt.title('Total Payments by Category in Natural Resources Agency')
plt.xlabel('Category')
plt.ylabel('Total Payments')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()