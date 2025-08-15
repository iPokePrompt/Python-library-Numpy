# filtering or boolean masking is used to filter elements of a numpy array based on a condition
import numpy as np
array = np.array([10,20,30,40,50])
filtered_array = array[array>30] # filtering elements greater than 30
print(filtered_array)