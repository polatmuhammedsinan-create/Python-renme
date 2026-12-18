# error => hata

#error
#print(a) # Name error
#int('1a2') # ValueError
#print(10/0) # ZeroDivisionError
#print('denem'e) # SyntaxError




# errer handling => hata yönetimi

# try:
#     x = int(input('x: '))
#     y = int(input('y: '))
#     print(x/y)
# except ZeroDivisionError:
#     print('y için 0 girilemez')
# except ValueError:
#     print('harf veya sembol girilemez')







# try:
#     x = int(input('x: '))
#     y = int(input('y: '))
#     print(x/y)
# except (ZeroDivisionError,ValueError) as e:                

#     print('Yanlış bilgi girdiniz')
#     print(e)







# try:
#     x = int(input('x: '))
#     y = int(input('y: '))
#     print(x/y)
# except:
#     print('Yanlış bilgi girdiniz')






# try:
#     x = int(input('x: '))
#     y = int(input('y: '))
#     print(x/y)
# except:
#     print('Yanlış bilgi girdiniz')
# else:
#     print('Hersşey yolunda')





while True:
    try:
        x = int(input('x: '))
        y = int(input('y: '))
        print(x/y)
    except Exception as ex:
        print('Yanlış bilgi girdiniz',ex)

    else:
        break
    finally:
        print('try except sonlandı')

