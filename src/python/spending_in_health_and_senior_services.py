import pandas as pd
import os
import matplotlib.pyplot as plt

df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
health_and_senior_services_data = df[df['Agency Name'] == 'HEALTH AND SENIOR SERVICES']
grouped_data = health_and_senior_services_data.groupby('Category Description')['Payments Total'].sum()
plt.figure(figsize=(12, 6))
grouped_data.plot(kind='bar', color='orange')
plt.title('Total Payments by Category in HEALTH AND SENIOR SERVICES Agency')
plt.xlabel('Category')
plt.ylabel('Total Payments')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()