


# def my_decorator(func):
#     def wrapper():
#         print('fonksiyondan önceki işlemler')
#         func()
#         print('fonksiyondan sonraki işlemler')
#     return wrapper

# def sayHello():
#     print("hello")
# def sayGreeting():
#     print("greeting")

# sayHello = my_decorator(sayHello)
# sayHello()


# def my_decorator(func):
#     def wrapper():
#         print('fonksiyondan önceki işlemler')
#         func()
#         print('fonksiyondan sonraki işlemler')
#     return wrapper

# @my_decorator
# def sayHello():
#     print("hello")

# sayHello()



def my_decorator(func):
    def wrapper(name):
        print('fonksiyondan önceki işlemler')
        func(name)
        print('fonksiyondan sonraki işlemler')
    return wrapper

@my_decorator
def sayHello(name):
    print("hello",name)

sayHello('ali')