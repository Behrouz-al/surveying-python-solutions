#This code is for the third question in the fourth chapter of DR.Mashhadi's book (4-3)
import numpy as np

df=6-4
B=np.array([
    [1,1,1,0,0,0],
    [0,1,0,1,1,1]
])
c=np.array([180,360]).T        #print(np.shape(c))==> (2,1)
l=np.array([60+3/3600,60+2/3600,60+1/3600,120+5/3600,120+5/3600,60+1/3600]).T          #print(np.shape(l))
w= B @ l - c
v_cap= -1 * B.T @ np.linalg.inv(B @ B.T) @ w
l_cap= l + v_cap
print(l_cap)