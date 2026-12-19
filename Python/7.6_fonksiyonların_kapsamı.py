#Global Scobe
# x = 'global x'

# def function():
#     # local scope
#     x = 'local x'
#     print(x)

# function()
# print(x)

# name = 'abdulcabbar'

# def changeName(new_name):
#     name = new_name
#     print(name)
# changeName('hüseyinbinhazar')
# print(name)


############


# name = 'global string'

# def greeting():
#     #name = 'çınar'

#     def hello():
#         #name = 'ahmet'
#         print('hello '+ name)
#     hello()
# greeting()


######################


x = 50 
def test(x):
    print(f'x is {x}')

    x = 100
    print(f'changed x is {x}')

test(x)
print(x)

def test():
    global x
    print(f'x is {x}')                      # x'i globalde değiştirme

    x = 100
    print(f'changed x is {x}')
test()
print(x)
