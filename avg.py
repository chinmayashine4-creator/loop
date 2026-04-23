import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("average.csv")

print(df)

plt.pie(df["total"], labels=df["students"])
plt.title("Students total maks")


plt.show()
