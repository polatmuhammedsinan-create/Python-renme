#key - value 

# 41 =>  kocaeli 34 => istanbul
# şehirler = ['kocaeli','istanbul']
# plakalar = [41,34]
# print(plakalar[şehirler.index('kocaeli')])
# print(plakalar[şehirler.index('istanbul')])
# # print(plakalar['kocaeli'])
# plakalar ={'kocaeli':41, 'istanbul':34}
# print(plakalar['kocaeli'])
# print(plakalar['istanbul'])
# plakalar['ankara'] = 6 # plakalar kümesine yeni plaka ekleme
# print(plakalar)
# plakalar['kocaeli'] = 'new value'
# print(plakalar)

users = {'sinan': {'age': 21,'job': ['student','farmer'], 'email':'polatmuhammedsinan@gmail.com'},
         'ahmet': {'age':41, 'job':'engineer' ,'email' :'ahmetcandündar@gmail.com.tr'}
         }
print(users['ahmet']) # bütün bilgileri verir
print(users['sinan']['job'][0]) # alt başlığı verir ve köşeli parantezle buna devam edebilirsin