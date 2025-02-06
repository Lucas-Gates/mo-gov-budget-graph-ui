import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Read the CSV file
file_path = '2001_STATE_EXPENDITURES.CSV'
data = pd.read_csv(file_path)

# Step 2: Filter the data
# Assuming the CSV has columns 'Category', 'State', and 'Expenditure'
# Adjust the column names based on your actual CSV file
natural_resources_data = data[data['Category'] == 'NATURAL RESOURCES']

# Step 3: Plot the data
plt.figure(figsize=(10, 6))
plt.bar(natural_resources_data['State'], natural_resources_data['Expenditure'], color='green')
plt.xlabel('State')
plt.ylabel('Expenditure')
plt.title('State Expenditures on Natural Resources in 2001')
plt.xticks(rotation=90)
plt.tight_layout()

# Show the plot
plt.show()