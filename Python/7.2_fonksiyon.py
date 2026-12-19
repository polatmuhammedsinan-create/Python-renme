# def sayHello(name):                             # burda isim zorunlu
#     print('Hello user: ' + name)

# sayHello()
# sayHello()
# sayHello()
# sayHello('sinan')

# def sayHello(name = 'user' ):                    # isim yoksa bu şekilde yazılmalı
#     print('Hello ' + name)

# sayHello()
# sayHello('cengiz')
# sayHello('ahmet')

# def sayHello(name = 'user'):
#     return 'Hello ' + name                      

# msg = sayHello('Sinan')
# print(msg)


# def total(num1, num2):
#     return num1 +num2
# result = total(10,20)
# print(result)

def yasHesap(dogumyili):
    return 2026 - dogumyili
yas = yasHesap(2005)
print(yas)


def EmekliligekacyilKaldi(dogumyili, isim):
    '''
    DOCSTRING: Doğum yılınıza göre emekliliğinize kaç gün kaldı
    INPUT: Dogum yılı
    OUTPUT: Hesaplanan yıl bilgisi
    '''
    yas = yasHesap(dogumyili)
    emeklilik = 65 - yas

    if emeklilik > 0:
        print(f'emekliliğinize {emeklilik} yıl kaldı.')
    else:
        print('emekli olabilirsiniz.')

EmekliligekacyilKaldi(1961,'Mahmut')
print(help(EmekliligekacyilKaldi))

