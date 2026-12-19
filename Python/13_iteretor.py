


#liste = [1,2,3,4,5,6]

# iterator = iter(liste)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# #print(next(iterator))

# for i in liste:
#     print(i)

liste = [1,2,3,4,5,6]
iterator = iter(liste)

while True:
    try:
        element = next(iterator)             # for döngüsü
        print(element)
    except StopIteration:
        break