import pandas as pd 

df = pd.read_csv('sales.csv')

df['revenue'] = df['revenue'] - df['discount']


high_sales = df[df['net_sales'] > 1000]


region = df.groupby('COUNTRY')['net_sales'].sum()


df.to_csv('updated_sales.csv', index=False)

df.to_parquet('updated_sales.parquet', index=False)


