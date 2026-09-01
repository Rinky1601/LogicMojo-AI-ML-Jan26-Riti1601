import pandas as pd

def merge_multi_key(df1, df2, on=None, how='inner', validate=None):
    return pd.merge(df1, df2, on=on, how=how, validate=validate)



sales = pd.DataFrame({
    'year': [2023, 2023, 2024, 2024],
    'quarter': ['Q1', 'Q2', 'Q1', 'Q2'],
    'product': ['A', 'A', 'A', 'A'],
    'revenue': [100, 150, 120, 180]
})

targets = pd.DataFrame({
    'year': [2023, 2023, 2024, 2024],
    'quarter': ['Q1', 'Q2', 'Q1', 'Q2'],
    'target': [90, 140, 110, 170]
})

result = merge_multi_key(sales, targets, on=['year', 'quarter'])
print(result)