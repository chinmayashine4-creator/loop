import pandas as pd

data = {
    "Name": ["Rocky", "Anu", "Maya", "Devi", "Angel", "Ram", "Pinky", "Ruby", "Rose", "John"],
    "Marks": [70, 68, 55, 80, 95, 45, 85, 75, 90, 65 ]
}
df = pd.DataFrame(data)

print(df)