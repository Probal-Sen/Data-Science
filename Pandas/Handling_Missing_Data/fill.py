import pandas as pd
data = {
    "Id":[1,2,3,4,5,6,7,8],
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,None,2,21,7,20,41,39],
    "Age":[20,20,21,20,20,None,21,22]
}
df= pd.DataFrame(data)
print("Before filling")
print(df)

#filling missing data by specific values
#df.fillna(value,inplace=True)
# df.fillna(0,inplace=True)
print("After Filling")
#fill all columns at a time
# df.fillna(df.mean(numeric_only=True),inplace=True)
# print(df)
#filling with mean value one by one column at a time
# df["Roll"].fillna(df["Roll"].mean(),inplace=True)
# df["Age"].fillna(df["Age"].mean(),inplace=True)
print(df)