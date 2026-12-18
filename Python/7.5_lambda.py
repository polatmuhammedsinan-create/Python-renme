# def square(num):   return num ** 2

# numbers =[1,3,5,6,7,9]
# result = list(map(square, numbers))

# for num in map(square, numbers):
#     print(num)
     # print(result)




# numbers = [1,3,5,7,9,11]
# result = list(map(lambda num: num**2 ,numbers))           # isimsiz bir fonksiyon yapabiliyoruz
# print(result)






# numbers = [1,3,5,7,9,11]
# square = lambda num: num**2 
#                                                             # bu şekildede kullanılabiliniyor
# result = list(map(square,numbers))
# print(result)






# square = lambda num: num**2
 
# result = square(3)                                          # fonksiyon gibi çalışır
# print(result)






numbers = [1,3,5,7,9,11,18,20,22]

def check_even(num):
    return num%2==0 

#result = list(filter(check_even,numbers))
result = list(filter(lambda num : num%2 == 0,numbers))

print(result)