#This code is for the eighth question in the fourth chapter of DR.Mashhadi's book (4-8)
import numpy as np
df=4-3
B= np.array([1.,1.,1.])
l=np.array([60 + 2/60 , 60 + 1/60 , 60]).T
w=B @ l -180
v_cap= -B.T * pow(B @ B.T,-1) * w
#print(v_cap)
l= l+ v_cap
print(f"The ABC is {l[0]}")