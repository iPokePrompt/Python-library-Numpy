# RESHAPING - it is used to change the shape of an array without changing its data.
import numpy as np
array = np.array([[1,2,3],[4,5,6],[7,8,9]])
reshaped_array= array.reshape(9,1)# reshaping the array to 9 row and 1 column
print(reshaped_array)
# reshaping does not change the data, it only changes the view of the data.