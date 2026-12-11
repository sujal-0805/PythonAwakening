import pandas as ps

df= ps.read_csv("students.csv")

df["total"] = df["math"] + df["physic"] + df["chem"]

print(df.sort_values("total" , ascending = False))

print(df.describe())
print(df["math"].mean())
