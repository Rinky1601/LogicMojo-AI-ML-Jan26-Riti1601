import pandas as pd
def extract_info(data):
    df=pd.DataFrame(data)
    return{
        'shape':df.shape,
        'columns':df.columns.to_list(),
        'dtypes':df.dtypes.astype(str).to_dict(),
        'stats':df.describe().to_dict(),
        'missingvalues':df.isnull().sum().to_dict(),
        'unique values':df.nunique().to_dict(),
        'memory usage':df.memory_usage(deep=True)

    }

data= {'Age': [25, 30, None, 35, 40],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'Salary': [50000, 60000, 70000, None, 90000]
    }

print(extract_info(data))

    