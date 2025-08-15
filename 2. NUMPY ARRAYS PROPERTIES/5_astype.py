# astype is used to change the data type of the numpy array
import numpy as np
array_astype= np.array([1,2,3,4,5])
int_array_astype = array_astype.astype(float)
print("array after astype conversion:",int_array_astype)
print(int_array_astype.dtype)