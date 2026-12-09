import pandas as pd

data = { "name" :["Sandy","Virendra","Tushar","Mahi"],
         "math" :[70,60,88,55],
         "physic" :[80,75,92,65],
         "chem" :[90,85,79,70]
       }

df = pd.DataFrame(data)

print(df)
print("Math mean : " ,df["math"].mean())

df["total"] = df["math"] + df["physic"] + df["chem"]

print(df)
print("Total Marks above 230 :" )
print(df[df["total"] > 230])
