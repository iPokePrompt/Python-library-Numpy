import numpy as np
array = np.array([1,2,3,4])

print(np.sum(array))
print(np.mean(array))
print(np.std(array))  # standard deviation
print(np.median(array))  # median
print(np.min(array))
print(np.max(array))
print(np.var(array))  # variance
print(np.prod(array))  # product of all elements
print(np.cumsum(array))  # cumulative sum
print(np.cumprod(array))
print(np.unique(array))  # unique elements
print(np.sort(array))
print(np.argsort(array))  # indices that would sort the array
print(np.clip(array, 2, 3))
