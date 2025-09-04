import pandas as pd
f=pd.read_csv('marketing.csv')
print(f.groupby('Marital_Status')['Education'].value_counts())

