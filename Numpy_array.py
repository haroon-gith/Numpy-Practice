import numpy as np

# l = []
# for i in range(1,5):
#     a = int(input("Enter your Number.."))
#     l.append(a)
# print(np.array(l))

# 2D Array
l= [[1,2,3,4],[0,5,6,7]]
ar2d=np.array(l)
print(ar2d)
print(ar2d.ndim)

# 3D Array
ar3d=np.array([[[1,2,3,4],[5,6,7,8],[9,10,11,12]]])
print(ar3d)
print(ar3d.ndim)

ar3=np.array([1,2,3,4] , ndmin=4)
print(ar3)
print(ar3.ndim)