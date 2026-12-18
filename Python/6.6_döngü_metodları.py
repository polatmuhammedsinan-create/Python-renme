# range------------------
# for item in range(50,100,10):                # 1. nerden başlıyacağı  2. kaça kadar devam edeveği  3. artış miktarı
#     print(item)


# print(list(range(1,100,10)))                  # tek başınada yazılabilir


# enumerate---------------

# index = 0
# greeting = 'Hello'

# for letter in greeting:
#     print(f'index: {index} letter: {greeting[index]}')
#     index += 1
    
#greeting = 'Hello'

# for index,letter in enumerate(greeting):
#     print(f'index: {index} letter: {letter}')
#     index += 1

# for item in enumerate(greeting):                # index verir
#     print(item)





# zip---------------------





list1 = [1,2,3,4,5]
list2 = ['a','b','c','d','e']

print(list(zip(list1,list2)))                               # listeleri birleştiriyo indexlerine göre



for item in zip(list1,list2):
    print(item)