import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("AJ1.csv")

print(df)

plt.scatter(df["NAME"], df["MARKS"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Graph")

plt.show()