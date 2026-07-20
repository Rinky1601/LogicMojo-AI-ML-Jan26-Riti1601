import pandas as pd
def create_pivot(df, index=None, columns= None , values=None,agg=None , margin=None , fill='0'):
    return df.pivot_table(index =index,columns=columns, values =values , aggfunc=agg , margins=margin , fill_value=fill)
                    
df = pd.DataFrame({
    'Department': ['HR', 'HR', 'IT'],
    'Month': ['Jan', 'Feb', 'Jan'],
    'Salary': [50000, 52000, 60000]
})

print("Pivot table:")


print(create_pivot(df,index='Department', columns='Month', values='Salary' , agg =['sum','mean'] ,margin='True' , fill='0'))


    
    
    
