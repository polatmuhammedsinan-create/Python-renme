import pandas as pd
from numpy.random import rand

df = pd.DataFrame(rand(3,3),index=["A","B","C"],columns= ['coloum1','coloum2',"coloum3"])

result = df
# result = df['coloum1']
# result = type(df["coloum1"])
# result = df[['coloum1','coloum2']]  # sütüna göre seçme



# # loc["row","coloum"]  =>  loc["row"] => loc[:,"coloum"]
# result = df.loc["A"]
# result = type(df.loc["A"])
# result = df.loc[:,"coloum1"]
# result = df.loc[:,['coloum1','coloum2']]
# result = df.loc[:,"coloum1":"coloum3"]   # sütünlar arasındakilerin hepsini alır
# result = df.loc[:,:"coloum2"]
# result = df.loc["A":"B",:"coloum2"]      # satırlar arasındakilerin hepsini alır
# result = df.loc["A","coloum2"]
# result = df.loc[["A","B"],["coloum2","coloum2"]]

df["coloum4"] = pd.Series(rand(3),["A","B","C"])
df["coloum5"] = df["coloum1"] + df["coloum3"]

result = print(df.drop("coloum5",axis= 1 ,inplace= True))    # inplace ana datanın değişip değişmeyeceğini ayarlıyor



print(df)
print(result)