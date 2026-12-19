import numpy as np
# result = np.array([1,2,3,4,5,6,])
# result = np.arange(10,100,3)
# result = np.zeros(10)
# result = np.ones(10)
# result = np.linspace(0,100,6)        # 6 parçaya böler  [  0.  20.  40.  60.  80. 100.]
# result = np.random.randint(0,10)     # random sayı üretit 0 ile 10 arasında 
# result = np.random.randint(20)
# result = np.random.randint(1,10,3)   # [7 9 4] rastgele 3 tane
# result = np.random.rand(5)           # 0 ile 1 arasında 5 tane sayı verir  [0.37610796 0.04557945 0.73584354 0.25553332 0.28822049]
# result = np.random.randn(5)            # negatifte verebilir ve sınırlama yok
# np_multi = np.arange(50)
# result = np_multi.reshape(5,10)
# print(np_multi.sum(axis=0))

rnd_numbers = np.random.randint(1,100,10)

print(rnd_numbers)
# result = rnd_numbers.max()             # rastgele oluşan 10 taneden en büyüğünü alır
# result = rnd_numbers.min()             # rastgele oluşan 10 taneden en küçüğünü alır

result = rnd_numbers.mean()              # rastgele oluşan 10 sayının ortalamasını verir
result = rnd_numbers.argmax()            # rastgele oluşan 10 taneden en büyüğünün indexini alır
result = rnd_numbers.argmin()            # rastgele oluşan 10 taneden en küçüğünün indexini alır


print(result)