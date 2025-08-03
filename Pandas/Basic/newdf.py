import pandas as pd
data = {
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,36,2,21,7,20,41,39],
    "Age":[21,20,21,20,20,20,21,22]
}
df= pd.DataFrame(data)
print(df)
#conversion
df.to_csv("NewList.csv",index=False)
#about file,coloumn,etc.
print(df.describe())
print(df.info())

#print specific cols
print(df["Name"])
print(df[["Name","Age"]])

#print filtered cols
higher_age= df[df["Age"]>20]
print(higher_age)