#numbers = []

# for x in range(1,11,2):
#     numbers.append(x)
# print(numbers)
    

# numbers = [x for x in range(11)]
# print(numbers)

#for x in range(11):
#    print(x**2)




# numbers = [x**2 for x in range(11)]
# print(numbers)




# numbers = [x*x for x in range(11) if x%3 == 0 ]
# print(numbers)



# myString = 'Hello'
# myList = []

# for letter in myString:
#     myList.append(letter)

# print(myList)



# myList = [letter for letter in myString]
# print(myList)

# years = [1992,1994,1987,1978,2005]
# ages = [2026-year for year in years]
# print(ages)

# resoults = [x if x%2==0 else 'tek' for x in range(1,11)]
# print(resoults)


# result = []

# for x in range(3):
#     for y in range(3):
#         result.append((x,y))

# print(result)

result = [ (x,y) for x in range(3)  for y in range(3)  ]
print(result)