import pandas as pd
data = {
    "Id":[1,2,3,4,5,6,7,8],
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,36,2,21,7,20,41,39],
    "Age":[20,20,21,20,20,20,21,22]
}
df= pd.DataFrame(data)
print("Sample Data Frame")
print(df)
#.sum(),.mean().mode(),....
avg_age=df["Age"].mean()
print(f"Average age is",avg_age)

total_age=df["Age"].sum()
print(f"Total age is",total_age)