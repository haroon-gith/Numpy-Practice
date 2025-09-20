import numpy as np

# Matrix in Numpy
a = np.matrix([[1,2],[5,6]])
b = np.matrix([[3,4],[7,8]])
print (a,"\n",b,"\n")

# Arithmetic Operations

print(np.add(a,b),"\n")
print(np.subtract(a,b),"\n")
print(a*b)