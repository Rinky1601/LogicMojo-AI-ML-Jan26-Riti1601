import pandas as pd
def create_dataframe(data,columns=None):

    if isinstance(data,dict):
        return pd.DataFrame(data)
    
    elif isinstance(data,list):
        if len(data)>0 and isinstance(data[0],dict):
            return  pd.DataFrame(data)
    
    if columns is None and isinstance(data[0],tuple):
         if isinstance(data[0][0],str):
            columns= data[0]
            data= data[1:]
         return pd.DataFrame(data, columns=columns)
    
    return pd.DataFrame(data)


print(create_dataframe({'A': [1, 2, 3], 'B': [4, 5, 6]}))

print(create_dataframe([{'A': 1, 'B': 4}, {'A': 2, 'B': 5}, {'A': 3, 'B': 6}]))

print(create_dataframe([
  ('id', 'name'),
   (1, 'Alice'),
   (2, 'Bob')
]))