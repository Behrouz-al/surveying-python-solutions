#This code is for the sixth question in the fourth chapter of DR.Mashhadi's book (4-6)
import numpy as np
df = 5 - 4
B=np.array([1.,1.,-1.])
#print(np.shape(B))
l=np.array([30+15/60+15/3600,20,50+15/60+18/3600]).T
#print(np.shape(l))
w= B @ l
v_cap= -B.T * pow(B @ B.T , -1) * w
#print(v_cap)
#print(np.shape(v_cap))
#print(np.shape(l))
l_cap= l + v_cap
#print(l_cap)
theta = 70 + 1/3600 - l_cap[1] - 30
print(f"Theta is {theta}")
