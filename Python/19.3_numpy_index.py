import numpy as np

numbers = np.array([0,5,10,15,20,25,50,75])
result = numbers[5]
result = numbers[-1]
result = numbers[0:3]
result = numbers[:3]
result = numbers[3:]
result = numbers[::-1]
result = numbers[::-2]


numbers2 = np.array([[0,5,10],[15,20,25],[50,75,85]])

result = numbers2[0]
result = numbers2[2]
result = numbers2[0,2]
result = numbers2[2,1]
result = numbers2[:,1]        # [[0,5,10],[15,20,25],[50,75,85]] hepsinden 1. indextekini alır
result = numbers2[:,2]        # [[0,5,10],[15,20,25],[50,75,85]] hepsinden 2. indextekini alır
result = numbers2[:,0:2]      # [[0,5,10],[15,20,25],[50,75,85]] hepsinden 0 ile 2. index arasını alır
result = numbers2[:,0:2]      # [[0,5,10],[15,20,25],[50,75,85]] hepsinden 0 ile 2. index arasını alır
result = numbers2[-1,:]
result = numbers2[:2,:2]

#print(numbers2)
#print(result)

arr1 = np.arange(0,10)
# arr2 = arr1   # referans
arr2 = arr1.copy()


arr2[0] = 20


print(arr1)
print(arr2)


