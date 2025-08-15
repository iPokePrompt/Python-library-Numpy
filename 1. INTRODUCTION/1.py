# one dimensional array using numpy
import numpy as np
arr=np.array([2,4,6,8,10])
print(arr)

# two dimensional array using numpy
import numpy as np
arr_2d=np.array([[1,3,5,7,9],
             [2,4,6,8,10],
             [2,3,5,8,9]])
print(arr_2d)

# three dimensional array using np
arr_3d=np.array([[1,2,3],[4,5,6]])
print(arr_3d)


# all valuess of array = zero
arr_zero=np.zeros((3,4))
print(arr_zero)

# all values of array = one
arr_one=np.ones((3,4))
print(arr_one)

# all values of array = any number
arr_any=np.full((3,4),4)
print(arr_any)