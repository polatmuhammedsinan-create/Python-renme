import numpy as np 

numbers1 = np.random.randint(10,100,6)
numbers2 = np.random.randint(10,100,6)

print(numbers1)
# print(numbers2)

result = numbers1 + numbers2
result = numbers1 + 10
result = numbers1 - numbers2
result = numbers1 - 10
result = numbers1 * numbers2
result = numbers1 * 10
result = numbers1 / numbers2

result = np.sin(numbers1)       # sinüs
result = np.sqrt(numbers1)      # karekök
result = np.log(numbers1)       # logaritma

mnumbers1 = numbers1.reshape(2,3)        #[[96 71 58]
                                         #[47 75 90]]


mnumbers2 = numbers2.reshape(2,3)       #[96 71 58]    bu şekilde çıkar
                                        #[47 75 90]]

# print(mnumbers1)
# print(mnumbers2)



result = np.vstack((mnumbers1,mnumbers2))                       #[[96 71 58]
                                                                #[47 75 90]
                                                                #[15 34 42]      bu şekilde çıkar
                                                                #[44 64 89]]

result = np.hstack((mnumbers1,mnumbers2))                       #[[51 89 17 13 43 60]
                                                                #[52 56 68 71 59 28]]    bu şekilde çıkar

result = numbers1 >= 50              # [True True True True True True]her birine bakar ve verilen değerden büyük olup oladığına bakar

result = numbers1 % 2 == 1




print(numbers1[result])
print(result) 
