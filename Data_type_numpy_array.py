import numpy as np

var = np.array([1,2,3,4,5,6])
print(f"Data type of var is.....{var.dtype}")
print(var)
print()

var1 = np.array([1.5,2,3.6,4,5,6])
print(f"Data type of var is.....{var1.dtype}")
print(var1)
print()

var3 = np.array(["a","f","s"])
print(f"Data type of var is.....{var3.dtype}")
print(var3)
print()

x2 = np.array([1,2,3,4,"a","r"])
print(f"Data type of x is.....{x2.dtype}")
print(x2)
print()

# Convertion of data types

x = np.array([1,2,3,4,5,6], dtype=np.int32)
print(f"Data type of x is.....{x.dtype}")
print(x)
print()

x2 = np.array([1,2,3], dtype= "f")
print(f"Data type of x is.....{x2.dtype}")
print(x2)
print()

x3 = np.array([1,2,3], dtype=np.complex64)
print(f"Data type of x is.....{x3.dtype}")
print(x3)
print()


# Direct Convertion
x4 = np.array([1,2,3,4,5,5,6])
d = x4.astype(float)
print(d.dtype)
print(x4.dtype)
print(x4)
print(d,"\n")

x4 = np.array([1,2,3,4,5,5,6])
d = x4.astype(bool)
print(d.dtype)
print(x4.dtype)
print(x4)
print(d)