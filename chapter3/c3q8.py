#This code is for the eighth question in the third chapter of DR.Mashhadi's book (3-8)
import numpy as np
import sympy as sp

l=np.matrix([3.6+100,2.06+101.6,2.02,108.05-2.37,106.07-0.38]).T
#sp.pprint(l)
A=np.matrix([
    [1,0],
    [1,0],
    [-1,1],
    [0,1],
    [0,1]
])
# calculating the heights h_E and h_F without considering the weight matrix
x_cap1= np.linalg.inv(A.T @ A) @ A.T @ l
print("the estimation of the unknowns without considering the weights:\n", x_cap1)
Cx_cap1=np.linalg.inv(A.T @ A)  # here, we assumed that the weight matrix P is equal to one (P=1).
print("the covariance matrix of the unknowns without considering the weights:")
sp.pprint(Cx_cap1)
#print(np.shape(Cx_cap1)) ==> to make sure that Cx_cap1 is 2*2
trace_Cx_cap1 = np.trace(Cx_cap1) #provides a measure of the total angle_variance of the estimated parameters
print(f"the trace of Cx_cap1 is: {trace_Cx_cap1}") # for further clarification, visit page 90 of my notebook.
print('Ω '*20)

#considering the distances as weights
d1, d2, d3, d4, d5 = 3., 3., 1., 1.5, 2
var1,var2,var3,var4,var5=pow(1/d1,2),pow(1/d2,2),pow(1/d3,2),pow(1/d4,2),pow(1/d5,2)
P1=np.diag([var1,var2,var3,var4,var5])
#sp.pprint(P1) ==> to check the weights matrix based on distances
x_cap2=np.linalg.inv(A.T @ P1 @ A)@ A.T @ P1 @ l
print("the estimation of the unknowns while considering the distances as weights is:")
sp.pprint(x_cap2)
Cx_cap2=np.linalg.inv(A.T @P1@ A)
print("the covariance matrix of the unknowns while considering the distance weights:")
sp.pprint(Cx_cap2)
trace_Cx_cap2 = np.trace(Cx_cap2) #provides a measure of the total angle_variance of the estimated parameters
print(f"the trace of Cx_cap2 is: {trace_Cx_cap2}")
print('ζ '*20)

# considering the number of Stationing Deployments(SD) as weights
sd1,sd2,sd3,sd4,sd5=105,112,34,52,67   #for further clarification on why we didn't inverse these values >>
                                       # for the weight matrix, read pages 90 and 91 of my notebook.
P2 = np.matrix(np.diag([sd1,sd2,sd3,sd4,sd5]))**2
#sp.pprint(P2) ==> to check the weights matrix based on the quantity of stationing
x_cap3=np.linalg.inv(A.T @ P2 @ A) @ A.T @ P2 @ l
print("the estimation of the unknowns while considering the stationing quantity as weights is:")
sp.pprint(x_cap3)
print("the covariance matrix of the unknowns while considering the station quantity  weights:")
Cx_cap3=np.linalg.inv(A.T @ P2 @ A)
sp.pprint(Cx_cap3)
trace_Cx_cap3 = np.trace(Cx_cap3) #provides a measure of the total angle_variance of the estimated parameters
print(f"the trace of Cx_cap3 is: {trace_Cx_cap3}")
print('Σ '*20)

#considering measuring tool's factory claimed accuracy (0.3mm/km)
P3=1/0.09 * np.diag([1/3,1/3,1,1/1.5,2]) # read pages 91 and 92  of notebook to understand what's happening
x_cap4=np.linalg.inv(A.T @ P3 @ A ) @ A.T @ P3 @ l
print("the estimation of the unknowns while considering the nominal accuracy as weight is:")
sp.pprint(x_cap4)
Cx_cap4=np.linalg.inv(A.T @ P3 @ A)
print("the covariance matrix of the unknowns while considering the accuracy  weight:")
sp.pprint(Cx_cap4)
trace_Cx_cap4 = np.trace(Cx_cap4) #provides a measure of the total angle_variance of the estimated parameters
print(f"the trace of Cx_cap4 is: {trace_Cx_cap4}")
print('π '*20)
# comparison of the traces will tell us which estimation and weight is better.
# the smaller the trace, the better the estimation.
print("the ultimate comparison!")
print(f"the trace of Cx_cap1 is: {trace_Cx_cap1}")
print(f"the trace of Cx_cap2 is: {trace_Cx_cap2}")
print(f"the trace of Cx_cap3 is: {trace_Cx_cap3}")
print(f"the trace of Cx_cap4 is: {trace_Cx_cap4}")