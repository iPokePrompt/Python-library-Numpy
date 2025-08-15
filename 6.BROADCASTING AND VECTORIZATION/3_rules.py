# matching dimension- [1,2,3] + [4,5,6] = [5,7,9]
# expanding dimension- [1,2,3] + [10] = [11,12,13]
# incompatible dimension- [1,2,3] + [[4,5,6]] = error
import numpy as np
array1 = np.array([1, 2, 3])
array2 = np.array([4, 5, 6])
result1 = array1 + array2
print(result1)

array3 = np.array([10])
result2 = array1 + array3
print(result2)

# incompatible dimension example
array4 = np.array([4, 5, 6,7,8,9])
result3 = array1 + array4
print(result3)