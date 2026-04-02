# COLETA

import pandas as pd
import numpy

# https://github.com/datasciencedojo/datasets
csv = 'netflix_titles.csv'

#dataframe do Pandas - estratura de dados do Pandas
df = pd.read_csv(csv)


print(df.describe(include='all'))

print(df.isnull().sum())
print('--------------------------------------------')

print(df.nunique())
print('--------------------------------------------')

print(df.drop_duplicates(inplace=True))
(df)

df['duration'].fillna(df['duration'].median(), inplace=true)
df.isnull().sum()