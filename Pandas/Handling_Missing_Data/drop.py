import pandas as pd
data = {
    "Id":[1,2,3,4,5,6,7,8],
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,None,2,21,7,20,41,39],
    "Age":[20,20,21,20,20,None,21,22]
}
df= pd.DataFrame(data)
print("Before Droping")
print(df)

#for droping rows of missing data
#df.dropna(axis=0/1,inplace=True) row=0,col=1
df.dropna(axis=0,inplace=True)
print("After Drop")
print(df)

