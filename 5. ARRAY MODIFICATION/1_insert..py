# insert - insert an element st a specific position in aarray
# def insert(array_name,position,element,axix);

import numpy as np
array = np.array([[1,2,3],[4,5,6],[7,8,9]])
inserted_array = np.insert(array, 1, [10,11,12], axis=0)