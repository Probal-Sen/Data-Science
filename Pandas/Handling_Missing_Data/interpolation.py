import pandas as pd
data = {
    "Id":[1,None,3,4,None,6,7,8],
    "Name":["Probal","Subham","Neehal","Adrish","Panja","Tanmay","Kusol","Pijush"],
    "Roll":[61,None,2,21,7,None,41,39],
    "Age":[20,20,21,20,20,None,21,22]
}
df= pd.DataFrame(data)
print("Before filling")
print(df)
print("After filling")
#filling the missing data using interpolation method it gives an estimated value
#df.interpolate(method="",axis= , inplace=True) method= linear,polynomial,time
df.interpolate(method="linear",axis=0,inplace=True)
print(df)