# splitting - split an array into multiple sub-arrays
# split(array_name, number_of_splits, axis);
# hsplit - split an array horizontally
# vsplit - split an array vertically

import numpy as np
array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
split_arrays = np.split(array, 3, axis=0)
print("Split Arrays:\n", split_arrays)