# Inheritance (Kalıtım): Miras 

#Person=> name , age , eat() , run() , drink()
#Student(Person), Teacher(Person)

#Animal => Dog(), cat()
class Person():
    def __init__(self,fname,lname):
        self.firstname = fname
        self.lastname = lname
        print('Person Created')
    def who_am_i(self):
        print('I am a porsen')
    def eat(self):
        print('I am eating')

class Student(Person):
    def __init__(self,fname,lname,number):
        Person.__init__(self,fname,lname)
        self.studentnumber = number
        
        
        print('Student Created')
        
        # override
    def who_am_i(self):
        print('I am a student')
    def sayHello(self):
        print('Hello I am a student')

class Teacher(Person):
    def __init__(self, fname, lname,branch):
        super().__init__(fname,lname,)
        self.branch = branch
    def who_am_i(self):
        print(f'I am a {self.branch} teacher.')


p1 = Person('Ali','Doğramacı')
s1 = Student('hazarfen','çelebi',123454)
t1 = Teacher('Mehmet','Polat','math')

print(p1.firstname + ' ' + p1.lastname)
print(s1.firstname + ' ' +  s1.lastname + ' ' + str(s1.studentnumber))

p1.who_am_i()
s1.who_am_i()
s1.eat()
s1.sayHello()
t1.who_am_i()