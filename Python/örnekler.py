website ="http://www.sadikturan.com"
course ="python Kursu: Baştan sona python programlama rehberiniz (40 saat)"
name, surname, age, job = "Bora","Yılmaz",32,"mühendis"
#1- 
result = len(course)
lenght = len(website)
#print(lenght)
#print(result)
#2-
www = website[7:10]
#print(www)
#3-
com = website[22:25]
aynı = website[lenght -3:lenght]
#print(com)
#print(aynı)
#4-
ilk = course[0:16]
son = course[-15:]
#print(ilk)
#print(son)
#5-
Ters = course[::-1] # cümleyi tersten yazdırır
Atlama = course[::3] # basamak atlar
S = "12345" * 5
#print(S[::3])
#print(Ters,Atlama)
#6-
#print("My name is " + name + " " + surname + ", " + "I am " + str(age) + " years old and my job is " + job )
#Kolayı = "Benim adım {} {}, Yaşım {} ve mesleğim {}".format(name,surname,age,job)
Kolayı = f"Benim adım {name} {surname}, Yaşım {age} ve mesleğim {job}"
#print(Kolayı)
#7-
K = "Hello world"
K = K[0:6] +'W'+ K[-4:]
print(K)
#8-
P = "abc " * 3
print(P)