# append - append an element at the end of an array

import numpy as np
array=np.array([[1,2,3],[4,5,6],[7,8,9]])
appended_array = np.append(array, [[10,11,12]], axis=0)
print(appended_array)