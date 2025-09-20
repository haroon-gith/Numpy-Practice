import numpy as np

# Shape function
a = np.array([1,2,3,4,5])
print(np.shape(a), "\n")

a1 = np.array([[1,2,3,4,5]])
print(np.shape(a1), "\n")

# Reshape function
b = np.array([1,2,3,4,5,6,7,8,9,10])
var =b.reshape(5,2)
print(var,"\n")

x = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
var1 =x.reshape(2,3,2)
print(var1,"\n")
var2 = var1.reshape(-1)
print(var2)
print(var2.ndim)