import pandas as pd 

df = pd.read_csv("sales.csv") 

df['revenue'] = df['revenue'].fillna(0)


df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE']) 
                                 
                   
df.rename(columns={'QTR_ID': 'QUARTER_ID'}, inplace=True)


