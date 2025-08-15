# stacking- stack multiple arrays along a new axis
# vstack - stack arrays in sequence vertically (row-wise)
# hstack - stack arrays in sequence horizontally (column-wise)

import numpy as np
array1 = np.array([[1, 2, 3], [4, 5, 6]])
array2 = np.array([[7, 8, 9], [10, 11, 12]])
stacked_v = np.vstack((array1, array2))
stacked_h = np.hstack((array1, array2))
print("Vertical Stack:\n", stacked_v)
print("Horizontal Stack:\n", stacked_h)
