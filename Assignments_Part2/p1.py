import pandas as pd

def series_stats(data):git remote add origin https://github.com/Rinky1601/Assignments---Part-2.git
    s=pd.Series(data)

    return{
         'mean': float(round(s.mean(), 2)),
        'median':float( s.median()),
        'std': float(round(s.std(), 2)),
        'var': float(round(s.var(), 2)),
        'min':float( s.min()),
        'max':float(s.max()),
        'q1':float(s.quantile(0.25)),
        'q3':float( s.quantile(0.75)),
        'skew':float(round(s.skew(), 2))
    }

result = series_stats([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(result)