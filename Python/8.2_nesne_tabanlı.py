# class

class Person:
    #class attributes
    address = ' no information'
    
    #constrcutor (yapıcı metod)
    def __init__(self,name,year):
        pass

        #object attributes
        self.name = name
        self.year = year
        #methods

    def intro():
        print('Hello There.')
    pass                                  # yer tutucu


# object (instance)

p1 = Person(year=1998,name='ali')
p2 = Person('ahmet',2004)
#updating
p1.name= 'sadrazam'
p1.address = 'kocaeli'

# accessing object attributes
print(f'P1 :name: {p1.name} year: {p1.year} address: {p1.address}')
print(f'P2 :name: {p2.name} year: {p2.year} address: {p2.address}')

# print(p1)
# print(p2)
# print(type(p1))
# print(type(p2))


