import pandas as pd
df=pd.read_csv("Iris.csv")
print(df)
print(df.isnull().sum())
df.interpolate(method="linear",axis=0,inplace=True)
print(df)
print(df.isnull().sum())
print(df.tail(50))