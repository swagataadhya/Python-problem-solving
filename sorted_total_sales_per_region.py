# You are given a CSV file sales.csv with columns:
# [‘Date’, ‘Region’, ‘Sales’]

# Write Python (Pandas) code to:
# Read the CSV
# Find the total sales per region
# Sort the result by total sales in descending order

import pandas as pd

df = pd.read_csv('sales.csv')

result = df.groupby('Region', as_index=False)['Sales'].sum().sort_values(by='Sales', ascending=False)
print(result)

