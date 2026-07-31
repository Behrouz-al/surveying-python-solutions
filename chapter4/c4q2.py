#This code is for the second question in the fourth chapter of DR.Mashhadi's book (4-2)
import numpy as np

df=3-1
B=np.array([
    [1,-1,0],
    [1,0,-1]
])
l=np.array([50.0,50.2,49.8]).T
w=B @ l
v_cap=-1*  B.T @ np.linalg.inv(B@B.T) @ w
print(v_cap)
l_cap= l + v_cap
vol=l_cap**3
print(vol)

