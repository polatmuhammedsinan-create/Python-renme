liste = ['1','2','5a','10b','abc','10','50']
#1----------------------

# for x in liste:
#     try:
#         result = int(x)
#         print(result)
#     except ValueError:
#         continue


#2---------------------

# while True:
#     sayi = input('sayı: ')
#     if sayi == 'q':
#         break
#     try:
#         result= float(sayi)
#         print('Girdiğiniz sayi: ' + str(result))
#         break
#     except ValueError:
#         print('Geçersiz sayi')
#         continue

# 3-----------------------



# def checkPassword(parola):
#     turkce_karakter = 'şçüğöİı'

#     for i in parola:
#         if i in turkce_karakter:
#             raise TypeError('Parola türkçe olamaz')
#         else:
#             pass
#     print('geçerli parola')

# parola = input('Parola: ')




# try:
#     checkPassword(parola)
# except TypeError as err:
#     print(err)



#4--------------------

def faktöriyel(x):
    x = int(x)

    if x < 0:
        raise ValueError('Faktöriyel Negatif olamaz')
    result = 1
    for i in range(1, x+1):
        result *= i
    return result

for x in [5,10,20,-3,'10a']:
    try:
        y = faktöriyel(x)
    except ValueError as err:
        print(err)
        continue
    print(y)