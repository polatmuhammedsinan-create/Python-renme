# Dosya açmak ve oluşturmak için open() fonksiyonu kullanılır.
# Kullanımı: open(dosya_adi,dosya_erişme_modu)
# dosya_erişme_modu => dosyayı hangi amaçla açtığımızı belirtir.



# ---------------------- "w": (Write) yazma modu. Dosyayı konumda oluşturur.----------------------
    #:Dosya zaten varsa içeriği siler ve yenisini ekler 

# file = open('newfile.txt','w')
# file.close()   # dosya kapatma
# print(file)
# file = open('newfile.txt','w',encoding='utf-8')    # encoding='utf-8' türkçe karakterleri anlayabiliyor
# file.write('Muhammed Sinan Polat')
# file.close()



# ----------------------"a": (Append) ekleme. Dosya konumda yoksa oluşturur.----------------
    #: Dosyanın üzerine ekler

# file = open('newfile.txt','a',encoding='utf-8')
# file.write('Muhammed Sinan Polat')
# file.close()



# -----------"x": (Create) oluşturma. Dosya zaten varsa hata verir.-------------------

#file = open('newfile.txt','x',encoding='utf-8')



# ---------------"r": (Read) okuma. varsayılan. dosya konumda yoksa hata verir.-----------------
    #: Varsayılan olarak gelir.


# file = open('newfile.txt')
# print(file)


# try:
#     file = open('newfile2.txt')
# except FileNotFoundError:
#     print('Dosya bulunamadı')
# finally:
#     file.close()
#     print('Dosya kapandı')





# file = open('newfile.txt','r')
# # # for döngüsü
# # for i in file:
# #     print(i)



# # read() fonksiyonu

# content1 = file.read()
# print('içerik 1')
# print(content1)
# content2 = file.read(5)
# print('içerik 2 ')
# print(content2)
# file.close()




# file = open('newfile.txt','r',encoding='utf-8')

# content = file.read()
# print(content)
# file.close()


#-----------------  dosyayı kapatmak için with de kullanabiliriz-------------------

# with open('newfile.txt','r',encoding='utf-8') as file:
#     content = file.read()
#     print(content)
#     file.seek(0)            # kürsörün nerede olacağını seçer
#     print(file.tell())


#-------------sayfa başında güncelleme--------------------

# with open('newfile.txt','r+',encoding='utf-8') as file:
#     file.seek(50)
#     file.write('Deneme')


# with open('newfile.txt','r+',encoding='utf-8') as file:
#     print(file.read())



# ----------- sayfa sonunda güncelleme-----------------



# with open('newfile.txt','a',encoding='utf-8') as file:
#     file.write('\nturan')

# with open('newfile.txt','a',encoding='utf-8') as file:
#     print(file.read())



# ------------sayfa ortasında güncelleme--------------


with open('newfile.txt','r+',encoding='utf-8') as file:
    list = file.readlines()
    list.insert(1,'Ali korkmaz\n')
    file.seek(0)
    for i in list:
        file.write(i)

with open('newfile.txt','r',encoding='utf-8') as file:
    print(file.read())



