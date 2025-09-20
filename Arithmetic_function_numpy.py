import numpy as np

a = np.array([1,2,3,5,7,82,2,4])
# print(np.min(a), "\n")
# print(np.max(a), "\n")
# print(np.argmax(a),np.argmin(a), "\n")
# print(np.sqrt(a), "\n")
# print(np.sin(a), "\n")
# print(np.cos(a), "\n")
# print(np.cumsum(a), "\n")

a1 = np.array([[1,2,3,5,7,82,2,4],[2,3,4,5,6,7,8,9]])
print(np.min(a1,axis=0), "\n")
print(np.max(a1,axis=1), "\n")
print(np.argmax(a1),np.argmin(a1), "\n")
print(np.sqrt(a1), "\n")
print(np.sin(a1), "\n")
print(np.cos(a1), "\n")
print(np.cumsum(a1), "\n")