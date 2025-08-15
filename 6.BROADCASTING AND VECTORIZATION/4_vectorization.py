# vectorization - vectorization is a technique that allows you to perform operations on entire arrays without the need for explicit loops.
# It is used to speed up operations by applying them to entire arrays at once.
list1= [1,2,3]
list2=[4,5,6]

result= [x+y for x,y in zip(list1,list2)]
print(result)

# olution 
import numpy as np
array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])
result = array1 + array2
print(result)