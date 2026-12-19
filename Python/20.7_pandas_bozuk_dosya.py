import pandas as pd
import numpy as np

data = np.random.randint(10,100,15).reshape(5,3)
df = pd.DataFrame(data, index= ['a','c','e','f','h'], columns= ['coloum1','coloum2','coloum3'])
df = df.reindex(['a','b','c','d','e','f','g','h'])
newColoum = [np.nan,30,np.nan,51,np.nan,30,np.nan,10]
df["coloum4"] = newColoum


result = df
result = df.drop("coloum1",axis=1)
result = df.drop(["coloum1","coloum2"],axis=1)
result = df.drop("a",axis=0)

result = df.isnull()
result = df.notnull()
result = df.isnull().sum()
result = df[df['coloum1'].isnull()]
result = df[df['coloum1'].isnull()]['coloum1']
result = df[df['coloum1'].notnull()]['coloum1']
result = df[df['coloum1'].notnull()]

result = df.dropna() # axis = 0 => satıra
result = df.dropna(axis=1) # axis = 1 => sütün
result =df.dropna(how="any")
result =df.dropna(how="all")
result =df.dropna(subset= ["coloum1","coloum2"],how="all")
result =df.dropna(subset= ["coloum1","coloum2"],how="any")
result =df.dropna(thresh=2)
result =df.dropna(thresh=4)  # En az sayıda normal veri


result = df.fillna(value="no input")
result = df.fillna(value= 1)

result =df.sum()
result =df.sum().sum()
result =df.size
result =df.isnull().sum()
result =df.isnull().sum().sum()

def ortalama(df):
    toplam = df.isnull().sum()
    adet = df.size - df.isnull().sum().sum()
    return toplam / adet

result = df.fillna(value=ortalama(df))



print(result)
#print(df)


