import numpy as np

# Transpose function
# a = np.matrix([[1,2,3,7],[4,5,6,1]])
# print(a,"\n")
# print(np.transpose(a),"\n")
# print(np.swapaxes(a,axis1=0,axis2=1))


# Inverse function
a1 = np.matrix([[1,2],[4,5]])
print(a1,"\n")

print(np.linalg.inv(a1))

# Power function
a2 = np.matrix([[1,2],[4,5]])
print(a2,"\n")
print(np.linalg.matrix_power(a2,2))


# Determinate function
a3 = np.matrix([[1,2,3],[4,5,5],[3,4,2]])
print(a3,"\n")
print(np.linalg.det(a3))