import pandas as pd
import numpy as np
df=pd.read_csv("employee_records.csv")
print(df.isnull().sum())
df["Years_Experience"].fillna(df["Years_Experience"].mean(),inplace=True)
df.replace([np.inf,-np.inf],np.nan,inplace=True)
df.fillna(df.mean(numeric_only=True),inplace=True)
print(df.isnull().sum())
df.to_csv("Cleaned_copy.csv",index=False)
print("File saved ✅")