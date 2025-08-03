import pandas as pd
data = {
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,36,2,21,7,20,41,39],
    "Age":[21,20,21,20,20,20,21,22]
}
df= pd.DataFrame(data)
print(df)

#using normal method
df["Weight"] = [60,56,89,84,87,56,45,90]
print(df)

#using insert method
df.insert(0,"Id",[1,2,3,4,5,6,7,8])
print(df)