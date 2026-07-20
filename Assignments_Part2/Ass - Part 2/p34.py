import pandas as pd

def filter_with_query(df, query_string):
    return df.query(query_string)

df = pd.DataFrame({
    'age': [25, 30, 35, 40, 45],
    'salary': [50000, 60000, 70000, 80000, 90000],
    'department': ['IT', 'HR', 'IT', 'Sales', 'IT']
})

threshold = 65000

print("Age > 30 and salary > threshold:")
print(filter_with_query(df, "age > 30 and salary > @threshold"))
