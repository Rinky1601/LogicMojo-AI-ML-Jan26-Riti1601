import pandas as pd
import numpy as np
def merge(df1,df2,on=None,how= None):
    return pd.merge(df1, df2, on=on, how=how )



df1 = pd.DataFrame({
    'key': ['A', 'B', 'C'],
    'value1': [1, 2, 3]
})

df2 = pd.DataFrame({
    'key': ['B', 'C', 'D'],
    'value2': [4, 5, 6]
})

print("Inner join:")
print(merge(df1, df2, on='key', how='outer'))
