import pandas as pd
import numpy as np


# data
numbers = [10,20,30,40]
leters = ['a','b','c','d']
scaler = 5
dict = {'a':10,'b':20,'c':30,'d':40 }
random_numbers = np.random.randint(10,100,6)



#pandas_series = pd.Series(numbers)

                                    # 0    10
                                    # 1    20
        # cevap                     # 2    30
                                    # 3    40
                                    # dtype: int64


#pandas_series = pd.Series(leters)

                                    # 0    a
                                    # 1    b
        # cevap                     # 2    c
                                    # 3    d
                                    # dtype: str


#pandas_series = pd.Series(5,[0,1,2,3])      

                                    # 0    5
                                    # 1    5
        # cevap                     # 2    5
                                    # 3    5
                                    # dtype: int64


#pandas_series = pd.Series(numbers, ['a','b','c','d'])      

                                    # a    10
                                    # b    20
        # cevap                     # c    30
                                    # d    40
                                    # dtype: int64

#pandas_series = pd.Series(dict)

                                    # a    10
                                    # b    20
        # cevap                     # c    30
                                    # d    40
                                    # dtype: int64

#pandas_series = pd.Series(random_numbers)

                                    # 0    22
                                    # 1    85
                                    # 2    81
        # cevap                     # 3    81
                                    # 4    33
                                    # 5    40
                                    # dtype: int32

pandas_series = pd.Series([[10,20,30,40,50],['a','b','c','d','e']])


result = pandas_series[1]
result = pandas_series[:2]
result = pandas_series.ndim    # boyutuna bakar 3D
result = pandas_series.dtype   #data tipini verir
result = pandas_series.shape
result = pandas_series.sum     # değerleri toplar
result = np.sqrt(pandas_series)# karekök alır



print(pandas_series)
print(result)