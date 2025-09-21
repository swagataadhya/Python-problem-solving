# Suppose you have a Pandas DataFrame df with columns:
# Write Python code to find the average salary per department.
# ['Name', 'Department', 'Salary']

import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
        'Department': ['HR', 'IT', 'HR', 'IT', 'Marketing'],
        'Salary': [60000, 75000, 65000, 80000, 70000]}
df = pd.DataFrame(data)
average_salary_per_department = df.groupby('Department')['Salary'].mean()
print(average_salary_per_department)