import pandas as pd
def groupby_agg (df,category,value, function):
    return df.groupby(category)[value].agg(function)

df = pd.DataFrame({
    'category': ['A', 'B', 'A', 'B', 'A', 'C'],
    'value': [10, 20, 30, 40, 50, 60],
    'count': [1, 2, 3, 4, 5, 6]
})


print("\nSum by category:")
print(groupby_agg (df,category='category',value='value',function='sum'))