# to find the no of dimensions of a numpy array
import numpy as np
array_ndim = np.array([1,2,3,4,5])
array2_ndim = np.array([[1,2,3],[4,5,6]])
arraymulti_ndim = np.array([[[1,2],[3,4]],[[5,6],[7,8]]])
print("No of dimensions in 1D array:", array_ndim.ndim)
print("No of dimensions in 2D array:", array2_ndim.ndim)
print("No of dimensions in 3D array:", arraymulti_ndim.ndim)