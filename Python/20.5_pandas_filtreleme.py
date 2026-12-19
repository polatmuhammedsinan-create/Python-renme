import pandas as pd
import numpy as np

data = np.random.randint(10,100,75).reshape(15,5)
df = pd.DataFrame(data, columns= ["coloum1","coloum2","coloum3","coloum4","coloum5",])

result = df

result = df.columns
result = df.head()
result = df.head(10)
result = df.tail()
result = df.tail(10)
result = df["coloum1"].head()                             #1. kolondan ilk 5 satır
result = df.coloum1                                       #1. kolonu getirir
result = df.coloum1.head()                                #1. kolondan ilk 5 satır
result = df[["coloum1","coloum2"]]
result = df[["coloum1","coloum2"]].head()
result = df[["coloum1","coloum2"]].tail()
result = df[5:15][["coloum1","coloum2"]].head()           # istediğimiz aralıktan istediğimiz sütün ve satırı alırız


# Filtreleme

result = df > 50                                          # True False olarak gösterir
result = df[df > 50]                                      # Verilen değerden küçük olanları "NaN" olarak gösterir diğerlei normal
result = df[df%2 == 0]
result = df["coloum1"] > 50
result = df[df["coloum1"] > 50][["coloum1","coloum2"]]
result = df[(df["coloum1"] > 50) & (df["coloum1"] <= 70)]
result = df[(df["coloum1"] > 50) & (df["coloum2"] <= 70)][["coloum1","coloum2"]]
result = df[(df["coloum1"] > 50) | (df["coloum2"] <= 70)][["coloum1","coloum2"]]
result = df.query("coloum1 >= 50 & coloum1 % 2 ==0")
result = df.query("coloum1 >= 50 & coloum1 % 2 ==0")[["coloum1","coloum2"]]










print(result)