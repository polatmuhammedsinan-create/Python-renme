import os
import datetime
# result = dir(os)
# print(result)



#os.chdir('C:\\')                         # yolu değiştiriyo
# result = os.name                        # İşletim sistemini söyler
# result = os.getcwd()                    # dosyanın hangi klasör içinde olduğunu söyler
# os.mkdir('newdirectory')                # Yeni dosya açar 
# os.makedirs('newdirectory/yeniklasör')  # klasörün altında dosya açar
# os.rename('newdirectory','yeniklasör')  # isim değiştirme
# os.rmdir('newdirectory')                # silme
# os.removedirs('yeniklasör/yeniklasör')  # silme alt klasör    




# result = os.listdir()                     # klasörde ne varsa liste olarak gösteriyo
# result = os.listdir('C:\\')               

# for dosya in os.listdir():
#     if dosya.endswith('.py'):
#         print(dosya)




# result = os.stat('Python')
# result = result.st_size/1024
# result = datetime.datetime.fromtimestamp(result.st_ctime)   # oluşturma tarihi 
# result = datetime.datetime.fromtimestamp(result.st_atime)   # son erişilme tarihi 
# result = datetime.datetime.fromtimestamp(result.st_mtime)   # değiştirilme tarihi



# os.system('notepad.exe')  # not defterini açar


# -----------------path-----------

# result = os.path.abspath('_os')                                            # dosyanın konumunu alıyoruz
# result = os.path.dirname('C:/Users/sina1/OneDrive/Desktop/Phyton/_os')     # tam konumu verilen dosyanın  dizin ismini alıyoruz
# result = os.path.dirname(os.path.abspath('_os.py'))                        # bu şekilde kullanılıyo
# result = os.path.exists('_os_modu.py')                                     # olup olmadığına bakar
result = os.path.isdir('C:/Users/sina1/OneDrive/Desktop/Phyton')             # dosya olup olmadığına bakar
result = os.path.isfile('C:/Users/sina1/OneDrive/Desktop/Phyton')            # klasöe olup olmadığına bakar
result = os.path.join('C://','deneme')                                       # yol oluşturur
result = os.path.split('C://deneme')                                         # 
result = os.path.splitext('_os.py')                                          # isim ve uzantıyı ayırır
#result = result[0]
result = result[1]


print(result)



