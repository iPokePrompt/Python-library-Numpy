# concatenate- concatenate two or more arrays along a specific axis

import numpy as np
array1 = np.array([1, 2, 3])
array2 = np.array([7, 8, 9])
concatenated_array = np.concatenate((array1, array2), axis=0)
print(concatenated_array)