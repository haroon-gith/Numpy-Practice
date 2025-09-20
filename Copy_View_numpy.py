
import numpy as np
var = np.array([1,2,3,4])
x = var.copy()
var[2]=40
print(var)
print(x,"\n")

# Using View function
var1 = np.array([[3,4,5]])
y = var1.view()
var1[0,1]=33
print(var1)
print(y)

