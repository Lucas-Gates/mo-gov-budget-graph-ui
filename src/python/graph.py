import pandas as pd
import os
import matplotlib.pyplot as plt

class Graph:
    def __init__(self):
        pass
    
    def create_by_agency_category(self, df, agency_name):
        social_services_data = df[df['Agency Name'] == f'{agency_name}']
        grouped_data = social_services_data.groupby('Category Description')['Payments Total'].sum()
        plt.figure(figsize=(12, 6))
        grouped_data.plot(kind='bar', color='lightblue')
        plt.title('Total Payments by Category in Social Services Agency')
        plt.xlabel('Category')
        plt.ylabel('Total Payments')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()