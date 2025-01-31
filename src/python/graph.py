import pandas as pd
import os
import matplotlib.pyplot as plt

class Graph:
    def __init__(self):
        self.df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))
    
    def by_agency_category(self, agency_name):
        agency_data = self.df[self.df['Agency Name'] == f'{agency_name}']
        grouped_data = agency_data.groupby('Category Description')['Payments Total'].sum()
        plt.figure(figsize=(12, 6))
        grouped_data.plot(kind='bar', color='lightblue')
        plt.title('Total Payments by Category in Social Services Agency')
        plt.xlabel('Category')
        plt.ylabel('Total Payments')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()
    
    def by_agency_category_description(self, agency_name, category_description):
        filtered_data = self.df[(self.df['Agency Name'] == f'{agency_name}') & (self.df['Category Description'] == f'{category_description}')]
        grouped_data = filtered_data.groupby('Detail Description')['Payments Total'].sum()
        plt.figure(figsize=(12, 6))
        grouped_data.plot(kind='bar', color='lightblue')
        plt.title('Total Payments by Detail Description in Secondary and Primary Education - Program Distributions')
        plt.xlabel('Detail Description')
        plt.ylabel('Total Payments')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()