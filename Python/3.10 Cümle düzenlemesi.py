massage = 'sa AS nasılsın'
#massage = massage.upper() #Hepsini büyütür
# massage = massage.lower() #Hepsini küçültür
# massage = massage.title() #Kelimelerin ilk harfini büyütür
# massage = massage.capitalize() #Cümlenin ilk harfini büyütür
# massage = massage.strip() #Cümlenin başındaki ve sonundaki boşluğu siler
#massage = massage.split() #Her kelimeyi boşluklardan dizi olarak ayırır
#massage = massage.split('.') Noktadan ayırır
#massage = ' '.join(massage) #Eğer kelimeleri ayırırsak ayrılan yeri parantez içine alınan sembol veya harfle birleştirebiliriz


#İndex = massage.find('AS') # Cümlede Arar ve ilk harfin numarasını verir

#isFound = massage.startswith('s') # cümle bu harfle başlayıp başlamadığını söyler
#isFound = massage.endswith('n')
#massage = massage.replace('A','a') # cümleyi harfi kelimeyi değiştirebilir
massage = massage.center(50,'*') # 100 karakterlik alan verir
#print(isFound)
#print(İndex)
print(massage)