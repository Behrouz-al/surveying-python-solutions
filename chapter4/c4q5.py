#This code is for the fifth question in the fourth chapter of DR.Mashhadi's book (4-5)
import numpy as np
df=4-3
B = np.array([
    [1, 1, 1, 0]
])
#print(np.shape(B))
c = np.array([180])
l = np.array([np.radians(59 + 59/60 + 58/3600),
              np.radians(59 + 59/60 + 51/3600),
              np.radians(59 + 59/60 + 54/3600),
              1000])
c_l = np.array([
    [np.radians(25/3600),0,0,0],
    [0,np.radians(25/3600),0,0],
    [0,0,np.radians(25/3600),0],
    [0,0.,0,pow(0.05,2)]
])
P=np.linalg.inv(c_l)
w= B @ l -c
v_cap=-1* np.linalg.inv(P) @ B.T @ np.linalg.inv(B @ np.linalg.inv(P) @ B.T) @ w
l_cap=l + v_cap
print(l_cap)
# I don't know how to find the coordinates of B.
