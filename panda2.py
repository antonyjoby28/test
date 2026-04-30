import pandas as pd 
data = {
    "calories":[500,200,205],
    "duration":[50,40,45]
}
df = pd.DataFrame(data)
print(df)
print(df.loc[0])