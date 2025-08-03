import pandas as pd
df =pd.read_csv("Cars.csv",encoding="latin")
print(df)
print("Columns are -\n")
print(df.columns)
print("Size : ",df.shape)
print(df.info())

#isnull() is used to see missing data True=data missins , False = Data present
#isnull().sum() returns how many data are missing in the columns 
print(df.isnull().sum())