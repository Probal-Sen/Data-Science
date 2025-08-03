import pandas as pd
data1={
    "Id":[1,2],
    "Name":["Probal","Subham"]
}
data2={
    "Id":[3,4],
    "Name":["Adrish","Neehal"]
}
df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)

#pd.concat([df1,df2],axis=0/1,ignore_index=True)
print("Vertically")
df=pd.concat([df1,df2],axis=0,ignore_index=True)
print(df)
print("Horizontally")
df=pd.concat([df1,df2],axis=1,ignore_index=True)
print(df)