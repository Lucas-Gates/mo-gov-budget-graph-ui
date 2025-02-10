import pandas as pd
import os
import matplotlib.pyplot as plt

def by_year(agency_name, category_description=None, detail_description=None):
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
        grouped_data.plot(kind='line', color='lightblue')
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

def main():

    by_year('ELEMENTARY AND SECONDARY EDUCATION', "PROGRAM DISTRIBUTIONS")
    print("Elementary and Secondary Education - Program Distributions")

if __name__ == "__main__":
    main()