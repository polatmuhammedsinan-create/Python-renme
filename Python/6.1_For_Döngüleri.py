# numbers = [1,2,3,4,5,6,7,8,9,10]

# for num in numbers:
#     print(num)




# names = ['sinan','ahmet','salih','cengiz']

# for name in names:
#     print(f'my name is {name}')



# name = 'sinan polat'

# for n in name:
#     print(n)


# tuple = [(1,2),(3,4),(5,6),(7,8),(9,10)]

# for t in tuple:                               # tuple eleman sayısı kadar tekrar yazar bu şekil = [(1,2),(3,4),(5,6),(7,8),(9,10)]
#     print(tuple)


# tuple = [(1,2),(3,4),(5,6),(7,8),(9,10)]

# for t in tuple:                                 # (1,2) bu şekilde çıktı çıkar  eleman sayısı kadar tekrar yazar
#     print(t)


# tuple = [(1,2),(3,4),(5,6),(7,8),(9,10)]

# for a,b in tuple:
#     print(a,b)



# d = {'k1':1,'k2':2,'k3':3}

# for item in d :                                     # k1 k2 k3 şeklinde çıkar  eleman sayısı kadar tekrar yazar
#     print(item)


# d = {'k1':1,'k2':2,'k3':3}

# for item in d.items() :                             # ('k1',1) şeklinde çıkar  eleman sayısı kadar tekrar yazar
#     print(item)


d = {'k1':1,'k2':2,'k3':3}

for key,value in d.items():                           # k1 1 şeklinde çıkar      eleman sayısı kadar tekrar yazar
    print(key, value)