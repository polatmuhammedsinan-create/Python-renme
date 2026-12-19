def toplama(a,b):
    return a + b
def cikarma(a,b):
    return a - b
def carpma(a,b):
    return a * b
def bolme(a,b):
    return a / b

def islem(f1,f2,f3,f4,islem_adi):
    if islem_adi == 'toplama':
        print(f1(2,5))
    elif islem_adi == 'çikarma':
        print(f2(4,6))
    elif islem_adi == 'carpma':
        print(f3(5,9))
    elif islem_adi == 'bolme':
        print(f4(8,4))
    else:
        print('Geçersiz işlem')


islem(toplama,cikarma,carpma,bolme,'toplama')
islem(toplama,cikarma,carpma,bolme,'çikarma')
islem(toplama,cikarma,carpma,bolme,'carpma')
islem(toplama,cikarma,carpma,bolme,'bolme')
