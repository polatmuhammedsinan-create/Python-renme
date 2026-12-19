# ehliyet alabilme


# isin = input('Adınız: ')
# yas = int(input('Yaşınız: '))
# egitim = input('Eğitim bilginiz: ')
# if (yas >= 18):
#     if(egitim == 'lise' or egitim == 'üniversite'):
#         print('Ehliyet sınavına girebilirsiniz')
#     else:
#         print('ehliyet için lise veya üniversite mezunu olmalısınız')
# else :
#     print('ehliyet için 18 yaş ve üzerinde olmalısınız')


# sınav sonucu hesaplama 


# sınav1 =float(input('1. Yazılınız: '))
# sınav2 =float(input('2. Yazılınız: '))
# sozlu =float(input('Sözlu puanınız: '))

# sonuç = sınav1 * 0.40 + sınav2 * 0.40 + sozlu * 0.20

# if 0 <= sonuç <= 24:
#     print('genel notun: 0')
# elif 25 <= sonuç <= 44:
#     print('genel notun: 1')
# elif 45 <= sonuç <= 54:
#     print('genel notun: 2')
# elif 55 <= sonuç <= 69:
#     print('genel notun: 3')
# elif 70 <= sonuç <= 84:
#     print('genel notun: 4')
# else:
#     print('genel notun: 5')





# Araç muane 
import datetime

tarih = (input('Aracınız hangi tarihte trafiğe çiktı(2026/12/12): '))
tarih = tarih.split('/')
trafigecıkıs = datetime.datetime(int(tarih[0]),int(tarih[1]),int(tarih[2]))
simdi = datetime.datetime.now()
days = simdi - trafigecıkıs
print('Gün sayısı: {}'.format(days.days))


if days.days <= 365:
    print('1. Servis aralığı')
elif 365 < days.days <= 365*2:
    print('2. Servis aralığı')
elif 365 *2 < days.days <= 365*3:
    print('3. Servis aralığı.')
else :
    print('Hatalı süre bildirisi.')