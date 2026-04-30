import pandas as pd 
data = {
    "students":["Anjo","Glen","Dillu"],
    "marks":[50,40,45]
}
df = pd.DataFrame(data)
print(df)
print(df.loc[0])