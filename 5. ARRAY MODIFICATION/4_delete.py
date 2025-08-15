# delete - delete an element from a specific position in a array
# def delete(array_name, position, axis);

import numpy as np
array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
deleted_array = np.delete(array, 1, axis=0)
print(deleted_array)