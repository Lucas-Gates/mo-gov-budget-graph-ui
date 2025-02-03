import pandas as pd
import os
import matplotlib.pyplot as plt

class Graph:
    def __init__(self):
        self.df = pd.read_csv(os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", '2024_State_Expenditures.csv'))

    def by_agency(self):
        grouped_data = self.df.groupby('Agency Name')['Payments Total'].sum()
        plt.figure(figsize=(12, 6))
        grouped_data.plot(kind='bar', color='skyblue')
        plt.title('Total Payments by Agency')
        plt.xlabel('Agency Name')
        plt.ylabel('Total Payments')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()
    
    def by_agency_category(self, agency_name):
        agency_data = self.df[self.df['Agency Name'] == f'{agency_name}']
        grouped_data = agency_data.groupby('Category Description')['Payments Total'].sum()
        plt.figure(figsize=(12, 6))
        grouped_data.plot(kind='bar', color='lightblue')
        plt.title('Total Payments by Category in ' + f'{agency_name.lower().title()}' + ' Agency')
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
        plt.title('Total Payments by Detail Description in ' + f'{agency_name.lower().title()}' + " - " + f'{category_description.lower().title()}')
        plt.xlabel('Detail Description')
        plt.ylabel('Total Payments')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.show()

    def by_year(self, agency_name, category_description=None, detail_description=None):
        all_data = []
        for year in range(2000, 2025):
            file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", f'{year}_State_Expenditures.csv')
            if os.path.exists(file_path):
                df = pd.read_csv(file_path)
                filtered_data = df[(df['Agency Name'] == agency_name)]
                if category_description:
                    filtered_data = filtered_data[filtered_data['Category Description'] == category_description]
                if detail_description:
                    filtered_data = filtered_data[filtered_data['Detail Description'] == detail_description]
                if not filtered_data.empty:
                    filtered_data = filtered_data.copy() 
                    filtered_data.loc[:, 'Year'] = year 
                    all_data.append(filtered_data)

        if all_data:
            combined_data = pd.concat(all_data)
            grouped_data = combined_data.groupby('Year')['Payments Total'].sum()
            plt.figure(figsize=(12, 6))
            grouped_data.plot(kind='bar', color='lightblue')
            title = f'Total Payments by Year in {agency_name.lower().title()}'
            if category_description:
                title += f' - {category_description.lower().title()}'
            if detail_description:
                title += f' - {detail_description.lower().title()}'
            plt.title(title)
            plt.xlabel('Year')
            plt.ylabel('Total Payments')
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            plt.show()