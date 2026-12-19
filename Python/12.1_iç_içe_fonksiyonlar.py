# def greeting(name):
#     print('hello',name)

# sayHello = greeting
# print(sayHello)
# print(greeting)

# print(greeting('ali'))
# print(sayHello('ali'))

# del sayHello
# print(greeting)



#-----------------encapsulation-----------------
# def outher(num1):
#     print('outher')
#     def inner_increment(num1):
#         return num1 + 1
#     num2 = inner_increment(num1)
#     print(num1,num2)

# outher(10)

# def factorial(number):

#     def inner_factorial(number):
#         if number <= 1:
#             return 1
#         return number * inner_factorial(number - 1)

#     return inner_factorial(number)

# print(factorial(8))
