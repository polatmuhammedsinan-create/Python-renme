import pandas as pd

# s1 = pd.Series([3,2,0,1])
# s2 = pd.Series([0,3,7,2])

# data = dict(apples = s1, oranges = s2)
# df = pd.DataFrame(data)




# print(df)

# df = pd.DataFrame()
# df = pd.DataFrame([1,2,3,4,5,6])
# df = pd.DataFrame([['Ahmet',50],['Mehmet',70],['Zeynep',90],['mehmet',15]])

# data = [['Ahmet',50],['Mehmet',70],['Zeynep',90],['mehmet',15]]
# df = pd.DataFrame(data, index=[1,2,3,4], columns= ['name','grade'],dtype = float) #kolonlara isim verdik indexs verdik veritipini float yaptık


# liste = [['Ahmet',50],['Mehmet',70],['Zeynep',90],['Ali',15]]
# dict = {'name':['Ahmet','Ali','Mehmet','Zeynep'],'Grade':[50,70,80,15]}

#df = pd.DataFrame(dict,index=['212','232','236','895'])


dict_list = [
                {'name':'Ahmet','Grade':50},
                {'name':'Ali','Grade':70},
                {'name':'Mehmet','Grade':80},
                {'name':'Zeynep','Grade':15}
            ]

df = pd.DataFrame(dict_list,index=['212','232','236','895'])
 



print(df)







