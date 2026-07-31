#This code is for the thirteenth   question in the fourth chapter of DR.Mashhadi's book (4-13)
import numpy as np
l=np.array([1.5,1.6,1.49,1.51]).T
B=np.array([
    [1,-1,0,0],
    [1,0,-1,0],
    [1,0,0,-1]
])
w= B@ l
v_cap=-B.T @ np.linalg.inv(B @ B.T) @ w
print(v_cap)
l_cap= l + v_cap
print('*'*20)
print(l_cap)