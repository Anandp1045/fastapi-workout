import pandas as pd

df = pd.read_excel('salary.xlsx')

response = df.groupby('position').agg(
    total_salary=("salary", "sum"),
    avg_salary=("salary", "mean"),
    count=("salary", "count")
)

print(response)