import pandas as pd
import numpy as np

def analyze_dataframe(data):

    df=pd.DataFrame(data)
    #print(df)
    rows_any =print(df[df.isnull().any(axis=1)].index.tolist())
    rows_all=print(df[df.isnull().all(axis=1)].index.tolist())
    rows_dup=print(df[df.duplicated()].index.tolist())
    corr=df.corr()
    #print(corr)
    high_corr_tuples = []
    for col in corr.columns:
        for rows in corr.index:
            values=corr.loc[rows,col]
            if values > 0.9:
             high_corr_tuples.append((rows,col,round(values,3)))

    return {
    'rows_with_missing': rows_any,
    'rows_all_missing' : rows_all,
    'duplicate_rows'   :rows_dup,
    'highly_correlated_pairs': high_corr_tuples
}

   
data ={         
    'A': [1, 2, None, 4, 5],
    'B': [None, None, None, None, 5],
    'C': [1, 2, 3, 4, 5],
    'D': [1.1, 2.1, 3.1, 4.1, 5.1]
}

analyze_dataframe(data)