import pandas as pd

def concat_dataframes(df1, df2, axis=0, ignore_index=False):
    return pd.concat([df1, df2], axis=axis, ignore_index=ignore_index)



df1 = pd.DataFrame({'A': [1, 2], 'B': [3, 4]})
df2 = pd.DataFrame({'A': [5, 6], 'B': [7, 8]})

print("Vertical concatenation:")
print(concat_dataframes(df1, df2, axis=0))
