import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("AJ2.csv")

print(df)

plt.bar(df["Name"], df["Total"])
plt.xlabel("Name")
plt.title("Mrks graph")
plt.ylabel("Total")

plt.show()