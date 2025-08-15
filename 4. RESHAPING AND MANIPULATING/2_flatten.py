# flattening - it is used to convert  a multi-dimensional array into a one-dimensional array.
# .flatten() is a method that returns a copy of the array collapsed into one dimension.   -copy
# .raval() is a method that returns a flattened array, but it does not return a copy.   -view
import numpy as np
array = np.array([[1,2,3],[4,5,6],[7,8,9]])
flattened_array = array.flatten()  # flattening the array to one dimension
print(flattened_array)
# flattening changes the shape of the array to one dimension, but it does not change the data.
# The original array remains unchanged.
ravel_array = array.ravel()  # flattening the array to one dimension without making a copy
print(ravel_array)