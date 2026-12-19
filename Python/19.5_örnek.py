import numpy as np


# 1---------------------
result =np.array([10,15,30,45,60])

# 2----------------------
result =np.arange(5,16)

# 3----------------------
result =np.arange(50,101,5)

# 4-----------------------
result =np.zeros(10)

# 5-----------------------
result =np.ones(10)

# 6-----------------------
result =np.linspace(0,100,5)

# 7-----------------------
result =np.random.randint(10,30,5)

# 8-------------------------------
result =np.random.randn(10)

# 9------------------------------
result =np.random.randint(10,50,15).reshape(3,5)

# 10---------------------------------
#matris =np.random.randint(10,50,15).reshape(3,5)
# rawTotal = matris.sum(axis = 1)
# colTotal = matris.sum(axis = 0)
# print(rawTotal)
# print(colTotal)

# 11----------------------------------
#matris =np.random.randint(10,50,15).reshape(3,5)
# max = matris.max()
# min = matris.min()
# avg = matris.mean()

# print(max)
# print(min)
# print(avg)

# 12---------------------
matris =np.random.randint(10,50,15).reshape(3,5)
indexMax =matris.argmax()
indexMax =matris.argmin()

# print(indexMax)

# 13------------------------
arr = np.arange(10,20)
result=arr[:3]

# 14-------------------------
result = arr[::-1]

# 15-----------------------------
matris =np.random.randint(10,50,15).reshape(3,5)
result = matris[0]

# 16----------------------------
result = matris[1,2]

# 17------------------------------
result = matris[:,0]

# 18--------------------------------
result = matris **2

# 19-------------------------------
değer = np.arange(-50,50)
çift = değer[değer % 2 ==0]
result = çift[çift>0]


#print(değer)
print(result)