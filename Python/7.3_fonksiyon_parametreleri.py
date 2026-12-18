# def changename(n):
#     n = 'ada'

# name = 'yiğit'
# changename(name)
# print(name)

# def change(n):
#     n[0] = 'istanbul'

# sehirler = ['ankara','izmir','şanlıurfa']
# n = sehirler[:]   # slicing

# n[0] = 'istanbul'
# print(n)
# print(sehirler)                                       # orjinal liste bozulmaz yenisi değişir
# change(sehirler[:])
# print(sehirler)




# def add(a,b,c=0):
#     return sum((a,b,c))

#                                                          # 1 den fazla parametrede kullanmak zor olur
# print(add(10,20))
# print(add(10,20,40))

# def add(*toplama):
#     return sum((toplama))                                  # * kullanarak istediğimiz kadar parametre kullanabiliriz


# print(add(10,70,45,78,45,764,54,235,23,76))
# print(add(10,20,40))
# print(add(10,20))



# def add(*params):
#     print(params[1])
#     return sum(params)


# print(add(89,435,346,234,))

# def add(*params):
#     sum = 0
#     for n in params:
#         sum = sum + n
#     return sum


def disPlayUser(**args):
    for key,value in args.items():
        print('{} is {} '.format(key,value))

                                                                                      # iki yıldızla parametre gönderebiliriz
disPlayUser(Name = 'çınar', age = 21, city = 'istanbul')
disPlayUser(Name = 'Ahmet', age = 27, city = 'kocaeli', phone = '123456789')
disPlayUser(Name = 'Sinan', age = 47, city = 'Ankara', phone = '987654321', email = 'polatmuhammedsinan@gmail.com')


def myFunc(a, b, *args , **keywords):
    print(a)
    print(b)
    print(args)
    print(keywords)

myFunc(10,20,30,40,50, key1 = 'value1', key2 = 'value2')