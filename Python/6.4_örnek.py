# 1-----------------------


# sayılar = [1,3,5,7,9,12,19,21]


# x = 0
# while (x < len(sayılar):
#     print(sayılar[x])
#     x += 1



# 2---------------------


# sayı1 = int(input('Başlangıç sayısı giriniz: '))
# sayı2 = int(input('Bitiş sayısını giriniz: '))

# x = sayı1

# if (sayı1 > sayı2) :
#     print('Başlangıç bitişten büyük olamaz')
# else:
#     while (x <= sayı2) :
#         if x%2 == 1 :
#             print(x)
#             x += 1 
#         else:
#             x += 1  



# 3------------

# x = 100
# while 0 < x:
#     print(x)
#     x -= 1



# 4---------------

# number = []
# x = 1
# while x < 6 :
#     sayı = int(input(f'{x}.sayıyı giriniz: ')) 
#     number.append(sayı)                       # append listeye ekliyo
#     x += 1

# number.sort()                                 # sıralıyo büyüklüklerine göre
# print(number)






# 5-----------------

urunler =[]
adet = int(input('Ürün sayısı: '))
x = 0
while (x < adet):
    name = input('ürün ismi: ')
    price = input('Ürün fiyatı: ')
    urunler.append({'name': name,'price':price})
    
    x += 1

for urun in urunler:
    print(f"ürün adı: {urun['name']} ürün fiyatı: {urun['price']}")