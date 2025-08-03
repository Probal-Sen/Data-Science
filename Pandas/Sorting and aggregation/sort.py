import pandas as pd
data = {
    "Id":[1,2,3,4,5,6,7,8],
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,36,2,21,7,20,41,39],
    "Age":[20,20,21,20,20,20,21,22]
}
df= pd.DataFrame(data)
print("Before Sorting")
print(df)
print("After Sorting")

#sort single column
#df.sort_values(by="col_name",ascending=Ture/False,inplace=Ture)
df.sort_values(by="Roll",ascending=True,inplace=True)
print(df)