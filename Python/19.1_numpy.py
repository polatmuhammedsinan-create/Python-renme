import numpy as np

# Python list
py_list = [1,2,3,4,5,6,7,8,9]

# numpy array
np_arry = np.array([1,2,3,4,5,6,7,8,9])
# print(py_list)
# print(np_arry)
# print(type(py_list))
# print(type(np_arry))




py_multi = [[1,2,3],[4,5,6],[7,8,9]]
np_multi = np_arry.reshape(3,3)             # matrise dönüştürür

print(py_multi)
print(np_multi)

print(np_arry.ndim)
print(np_multi.ndim)


print(np_arry.shape)
print(np_multi.shape)




