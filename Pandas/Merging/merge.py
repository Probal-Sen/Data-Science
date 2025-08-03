import pandas as pd
data1={
    "Id":[1,2,3,4],
    "Name":["Probal","Subham","Adrish","Neehal"]
}
data2={
    "Id":[1,2,3,5],
    "Roll":[61,36,21,2]
}
df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)
#merge
#pd.merge(df1,df2, on ="same col name",how="type of join")
print("Outer join")
df_merged=pd.merge(df1,df2, on="Id",how="outer")
print(df_merged)
print("Inner join")
df_merged=pd.merge(df1,df2, on="Id",how="inner")
print(df_merged)
print("Leftr join")
df_merged=pd.merge(df1,df2, on="Id",how="left")
print(df_merged)
print("Right join")
df_merged=pd.merge(df1,df2, on="Id",how="right")
print(df_merged)