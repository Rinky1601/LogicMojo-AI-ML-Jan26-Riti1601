import pandas as pd
import numpy as np

def impute_missing(df, column, method='mean', groupby=None):
    df_new=df.copy()

    if method == mean:
        df_new[column]=df_new[column].fillna(df_new[column].mean())
        print(df_new)

    elif method == median:
        df_new[column]=df_new[column].fillna(df_new[column].median())
        print(df_new)

    elif method == bfill:
        df_new[column]=df_new[column].bfill()
        print(df_new)

    elif method == interpolation:
        df_new[column]=df_new[column].interpolate(method='linear')
        print(df_new)

    elif method == 'group_mean' :
         df_new[column] = df_new[column].fillna(
            df_new.groupby(groupby)[column].transform('mean')
         )

    
df = pd.DataFrame({
    'group': ['A', 'A', 'A', 'B', 'B', 'B'],
    'value': [10.0, None, 30.0, 40.0, None, 60.0]
})

print("Original:")
print(df)

    


    


