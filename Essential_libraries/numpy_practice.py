
#import numpy lib
import numpy as np

#crearing array
arr=np.array([1, 2, 3, 4, 5])
print("array",arr)

#array dimension
print("array dimension",arr.ndim)
print("array shape",arr.shape)
print("array size",arr.size)

#indexing 
print("first ele",arr[0])
print("last ele",arr[-1])
print("slicing",arr[1:4])#slicing

#statistics
print("mean",np.mean(arr))
print("median",np.median(arr))
print("maximum",np.max(arr))
print("minimum",np.min(arr))
print("sum",np.sum(arr))
print("standard deviation",np.std(arr))

#reshaping
arr=np.array([10,20,30,40,50,60])
arr1=arr.reshape(2,3) #2rows and 3 columns
print("reshaped array",arr1)