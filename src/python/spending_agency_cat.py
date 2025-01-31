import pandas as pd
import os
import matplotlib.pyplot as plt

df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
filtered_data = df[(df['Agency Name'] == 'ELEMENTARY AND SECONDARY EDUCATION') & (df['Category Description'] == 'PROGRAM DISTRIBUTIONS')]
grouped_data = filtered_data.groupby('Detail Description')['Payments Total'].sum()
plt.figure(figsize=(12, 6))
grouped_data.plot(kind='bar', color='lightblue')
plt.title('Total Payments by Detail Description in Secondary and Primary Education - Program Distributions')
plt.xlabel('Detail Description')
plt.ylabel('Total Payments')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()