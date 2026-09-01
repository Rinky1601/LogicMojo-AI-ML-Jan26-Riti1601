import pandas as pd
def analyze_missing(df):
    missing_counts=df.isnull().sum()
    total_rows=len(df)
    missing_percent=(missing_counts/total_rows) * 100
    missing_pattern=df.isnull()

    return{
        'missing_counts':missing_counts,
        'total_rows':total_rows,
        'missing_percent':missing_percent,
        'missing_pattern':missing_pattern
    }


df = pd.DataFrame({
    'A': [1, 2, None, 4, 5],
    'B': [None, 2, 3, None, 5],
    'C': [1, 2, 3, 4, 5]
})

result = analyze_missing(df)
print(result)