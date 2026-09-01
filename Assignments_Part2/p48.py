import pandas as pd
def string_op(df,column, operation):
    if operation  == 'extraction':
        return df[column].str.split('@').str[1]
    elif operation == 'replacement':
        return df[column].str.replace('-',' ')
    
df = pd.DataFrame({
    'email': ['alice@gmail.com', 'bob@yahoo.com', 'charlie@gmail.com'],
    'phone': ['123-456-7890', '234-567-8901', '345-678-9012']
})

print("Extract domain from email:")
print(string_op(df, column='phone', operation='replacement'))

