# def cube():
#     for i in range(5):
#         yield i ** 3

# generator = cube()
# iterator = iter(generator)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))



# def cube():
#     for i in range(5):
#         yield i ** 3

# iterator = cube()

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))



# def cube():
#     for i in range(5):
#         yield i ** 3

# for i in cube():
#     print(i)


liste = [i**3 for i in range(5)]
print(liste)

liste = (i**3 for i in range(5))
print(liste)