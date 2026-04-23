import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("marks.csv")

print(df)

plt.bar(df["Name "], df["marks"])
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Students Marks Graph")

plt.show()


