#This code is for the first question in the fourth chapter of DR.Mashhadi's book (4-1)
import numpy as np

df=12-5
P=1/0.09 * np.eye(12,12)
B=np.array([
    [0,0,1,0,0,0,1,-1,0,0,0,0],
    [0,1,0,1,0,-1,0,0,0,0,0,0],
    [0,0,0,0,1,1,0,0,0,1,0,0],
    [1,0,1,1,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,1,0,1,-1],
    [0,0,0,0,1,0,0,1,0,0,1,0],
    [0,0,0,0,1,0,0,1,-1,0,0,1]
])
l=np.array([10.1794,-3.2499,-5.1976,-4.9818,28.4865,8.2317,-11.039,-16.286,0.0179,-36.7182,-12.1999,-12.1366]).T
w= B @ l
#in this question, the vector c only includes zeros.
v_cap=-1* np.linalg.inv(P) @ B.T @ np.linalg.inv(B @ np.linalg.inv(P) @ B.T) @ w

l_cap= l + v_cap
print(l_cap)