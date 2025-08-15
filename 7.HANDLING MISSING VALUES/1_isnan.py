# np.isnan function - check if a value is a NaN (Not a Number)
# np.nan_to_num function - convert NaN to a specified number (default is 0)
# np.isfinite function - check if a value is finite (not NaN or infinity)

import numpy as np
arr = np.array([1, 2, np.nan, 4])
print(np.isnan(arr))
print(np.nan_to_num(arr,nan=5))
print(np.isfinite(arr))

# we can not compare NaN with other values

# infinity
import  numpy as np
arr=np.array([1,2,np.inf,4,5,-np.inf,7])
print(np.isinf(arr))
cleaned_array = np.nan_to_num(arr, nan=0, posinf=0, neginf=0)
print(cleaned_array)