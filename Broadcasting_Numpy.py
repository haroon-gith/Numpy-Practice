import numpy as np
# Broadcast error
# a = np.array([1,2,3,4])
# print(a.shape,"\n")
# b = np.array([1,2,3,4,5])
# print(b.shape,"\n")
# x = np.add(a,b)
# print(x)

# Without broadcast error
a = np.array([1,2,3,4])
print(a.shape,"\n")
b = np.array([2,3,4,5])
print(b.shape,"\n")
x = np.add(a,b)
print(x,"\n")

a1 = np.array([[1,2,3,4]])
print(a1.shape,"\n")
b1 = np.array([[1],[2],[3],[4],[5]])
print(b1.shape,"\n")
x = np.add(a1,b1)
print(x,"\n")

a3 = np.array([[1],[2]])
print(a3.shape,"\n")
b3 = np.array([[3,4,5],[6,7,8]])
print(b3.shape,"\n")
x = np.add(a3,b3)
print(x)