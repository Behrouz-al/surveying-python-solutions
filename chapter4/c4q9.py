#This code is for the ninth question in the fourth chapter of DR.Mashhadi's book (4-9)
import numpy as np
df=5-3
B=np.array([
    [1,0,0,0,-1],
    [0,1,-1,0,0]
])
l=np.array([2.,3.,3.10,1.,1.94]).T
w= B @ l
v_cap= -B.T @ np.linalg.inv(B @ B.T) @ w
#print(v_cap)
l_cap= l + v_cap
# l_4 does not get involved in the corrections
X_1= l_cap[0]* l_cap[1]         #6.0085
X_2= l_cap[3]* l_cap[4]         #1.97
sigma2_X1 = 0.5**2 * l_cap[1]**2 + 0.5**2 * l_cap[0]**2         #3.2958499999999997
sigma2_X2 = 0.5**2 * l_cap[4]**2 + 0.5**2 * l_cap[3]**2         #1.2202250000000001