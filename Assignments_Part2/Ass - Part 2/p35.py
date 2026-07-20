import pandas as pd
def select_top_n(df, n=5, column=None, columns=None, method=None, keep='all'):
    if column:
        if method == 'largest':
            return(df.nlargest(n,column))
        else:
            return(df.nsmallest(n,column))
    
    elif columns:
        ascending = (method == 'smallest')
        return df.sort_values(by=columns, ascending=ascending).head(n)
        
    return df.head(n)


df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    'score': [85, 92, 88, 92, 78],
    'time': [120, 100, 110, 95, 130]
})

print("Top 2 by score:")
print(select_top_n(df, n=2, column='score', method='largest'))
