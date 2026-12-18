# class Person:
#     #class attributes
#     address = ' no information'
    
#     #constrcutor (yapıcı metod)
#     def __init__(self,name,year):
#         pass

#         #object attributes
#         self.name = name
#         self.year = year
#         # instance methods

#     def intro(self):
#         print('Hello There. I am ' + self.name) 
    
#      # instance methods
#     def calculatrAge(self):
#         return 2026-self.year


# p1 = Person(year=1998,name='ali')
# p2 = Person('ahmet',2004)

# p1.intro()
# p2.intro()

# print(f'Adım: {p1.name} Yaşım: {p1.calculatrAge()}')
# print(f'Adım: {p2.name} Yaşım: {p2.calculatrAge()}')





class Circle:
    pi = 3.14

    def __init__(self, yariçap = 1):
        self.yariçap =yariçap

    def cevre_hesapla(self):
        return 2* self.pi * self.yariçap

    def alan_hesaplama(self):
        return self.pi * (self.yariçap**2)
        
c1 = Circle()  # yarıçap 1 olacak
c2 = Circle(5)

print(f'c1: alan = {c1.alan_hesaplama()} çevre = {c1.cevre_hesapla()}')
print(f'c2: alan = {c2.alan_hesaplama()} çevre = {c2.cevre_hesapla()}')
