#This code is for the eleventh question in the third chapter of DR.Mashhadi's book (3-11)
#this code needs revisiting, might be wrong
import numpy as np

#برای این کد شک دارم. the parametric model doesn't qualify very well.
l = np.array([25.42 + 98, 10.34, -98 -35.20, -15.54, 21.32, 4.82, -98 - 31.02, -26.11 ]).T
A=np.array([
    [1,0,0,0],
    [-1,1,0,0],
    [0,-1,0,0],
    [-1,0,1,0],
    [0,0,-1,1],
    [0,1,0,-1],
    [0,0,0,-1],
    [0,1,-1,0]
])
distances = [18.1, 9.4, 14.2, 17.6, 13.5, 9.9, 13.8, 14.0]
P = np.diag([1/(10*d) for d in distances]) #The "10 units per kilometer" means weights should be proportional to 1/(10×distance):
x_cap = np.linalg.inv(A.T@P@A)@A.T@P@l
print("least squares estimation of the gravitational accelerations:\n",x_cap.flatten())
print('% '*20)
v_cap=A@x_cap - l
print("the estimation of the residuals vector:\n",v_cap)
C_x_cap=np.linalg.inv(A.T@ P @ A)
#print(C_x_cap)
#degree of freedom(n-u)= 8-4=4
df=4
A_posteriori_factor_variance = (v_cap.T @ P @ v_cap) / df
print("secondary angle_variance factor: ", A_posteriori_factor_variance)