#  1------------

sayılar = [1,3,5,7,9,12,19,21]



# for sayı in sayılar:
#     if (sayı%3 == 0):
#         print(f'3 e bölünen sayılar: {sayı}')



#  2------------------

# toplam = 0

# for sayı in sayılar:
#     toplam = sayı + toplam
#    #toplam += sayı 
# print(f'toplam sayı: {toplam}')


#  3------------------------


# for sayı in sayılar:
#     if sayı%2 != 0:
#         print(sayı**2)



#   4------------------------

# sehirler = ['kocaeli','istanbul','ankara','izmir','şanlıurfa','rize']

# for sehir in sehirler:
#     if len(sehir) <= 5:
#         print(sehir)


#   5---------------------


urunler = [
    {'name':'samsung S6', 'price':'3000'},
    {'name':'samsung S7', 'price':'4000'},
    {'name':'samsung S8', 'price':'5000'},
    {'name':'samsung S9', 'price':'6000'},
    {'name':'samsung S10', 'price':'7000'}
    ]

# toplam = 0
# for urun in urunler:
#     fiyat = int(urun['price'])
#     toplam += fiyat
# print(f'toplam fiyat: {toplam}')



for urun in urunler:
    if (int(urun['price']) <= 5000):
        print(urun['name'])
                