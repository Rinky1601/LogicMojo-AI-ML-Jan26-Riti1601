import pandas as pd
def multi_agg(df, groupby):
    return df.groupby(groupby).agg({'salary':['mean','max','min'],
                                    'experience':['mean','max']
    })

df = pd.DataFrame({
    'department': ['IT', 'HR', 'IT', 'HR', 'Sales'],
    'employee': ['A', 'B', 'C', 'D', 'E'],
    'salary': [50000, 45000, 55000, 48000, 52000],
    'experience': [5, 3, 7, 4, 6]
})

result = multi_agg(df, groupby='department')
print(result)