# import math
# import math as islem
# value = islem.sqrt(49)
# value = math.factorial(5)
# value = math.floor(5.6)
# print(value)


# yöntem 2 


# def sqrt(x):                      
#     print('x: ' + str(x))


# from math import *                     # math ile ilgili herşeyi import etti 
# from math import factorial,sqrt,ceil   # istediklerimizi import ediyoruz


# def sqrt(x):
#     print('x: ' + str(x))               

# value = sqrt(9)
# print(value)



#random 



import random

# result = dir(random)
# result = help(random)
result = random.random()* 100   # 0.0 ile 1.0 arasında random 1 sayı üretir
result = int(random.uniform(10,100))
result = random.randint(1,100)  # 1 ile 100 arasında tam sayı verir rastgele

greeting = 'Hello World'
names = ['ali','ferhat','şirin','cenk','ahmet','salih']
result = names[random.randint(0,len(names) - 1)]
result = random.choice(names)
result = random.choice(greeting)

liste = list(range(10))
random.shuffle(liste)
result = liste

liste = range(100)
result = random.sample(liste,3)
result = random.sample(names,3)

print(result)