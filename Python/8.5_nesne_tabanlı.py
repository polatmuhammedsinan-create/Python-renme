mylist = [1,2,3]
# myString = 'my string'
# print(type(mylist))
# print(type(myString))

# print(len(mylist))
# print(len(myString))




class Movie():
    def __init__(self,title,director,duration):
        self.title = title
        self.director = director
        self.duration = duration
        print('Movie objesi oluşturuldu')
    def __str__(self):
        return f"{self.title} made by {self.director}"

    def __len__(self):
        return self.duration
    

m = Movie('jack sparov','falanfilan',120)



# print(str(mylist))
# print(str(m))
print(len(mylist))
print(len(m))
