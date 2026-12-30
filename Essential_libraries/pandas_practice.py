#import pandas
import pandas as pd

#series
a=pd.Series([1,2,3,4,5])
print("series",a)

#dataframe
b=pd.DataFrame({
    'Name':['Alice','Bob','Charlie'],
    'Age':[25,30,35]
    })
print("dataframe",b)

print("dataframe shape",b.shape)
print("dataframe info",b.info())
print("dataframe describe",b.describe())
print("dataframe head",b.head())#first 5 rows
print("dataframe tail",b.tail())#last 5 rows
print("dataframe indexing",b['Name'])
print("dataframe slicing",b[0:2])#slicing
print("dataframe filtering",b[b['Age']>30])#filtering
print("dataframe sorting",b.sort_values(by='Age'))#sorting