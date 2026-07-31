#This code is for the fifteenth question in the third chapter of DR.Mashhadi's book (3-15)
#for this specific code, read the documentation "question_15_chapter3_code_with_improvements"
import numpy as np
import matplotlib.pyplot as plt
#known heights
h1,h7=1213.1461,1234.4329
l=np.array([h1+10.1794,h1-3.2499,-5.1976,h1+4.9818,28.4865,8.2317,-11.0390,-16.2860,h7-0.0179,-36.7182,-12.1999,h7+12.1366]).T
A=np.array([
    [1,0,0,0,0],
    [0,0,1,0,0],
    [-1,1,0,0,0],
    [0,1,0,0,0],
    [0,-1,0,0,1],
    [0,1,-1,0,0],
    [1,0,0,-1,0],
    [0,1,0,-1,0],
    [0,0,0,1,0],
    [0,0,1,0,-1],
    [0,0,0,1,-1],
    [0,0,0,0,1]
])
# read pages 91 and 92  of notebook to understand what's happening
P=1/0.09 * np.diag([1/14.9, 1/35.3, 1/33.9, 1/44.4, 1/27.9, 1/49.9, 1/42.3, 1/10.9, 1/33.7, 1/13.1, 1/48.8, 1/19.])
x_cap=np.linalg.inv(A.T @ P @ A) @  A.T @ P @ l
print("the estimated heights :\n",x_cap.flatten())
print('⁂ '*20)
C_x_cap=np.linalg.inv(A.T @ P @ A)
print("the covariance matrix of estimated vector of the unknowns:\n",C_x_cap)
trace_C_x_cap=np.trace(C_x_cap)
std_dev = np.sqrt(np.diag(C_x_cap))
print("Standard deviations of estimated heights:")
print(std_dev)
print("trace of the covariance matrix of estimated vector of the unknowns\n", np.sqrt(trace_C_x_cap)) #The square root of the trace of the covariance matrix (a global measure)
#degree of freedom(n-u)=12-5=7
df=7
# Calculate residuals
v_cap = A @ x_cap - l
A_posteriori_factor_variance = (v_cap.T @ P @ v_cap) / df
print("secondary factor angle_variance: \n",A_posteriori_factor_variance)

#plotting the residuals
plt.figure(figsize=(10, 5))
plt.stem(v_cap)
plt.axhline(0, color='red', linestyle='--')
plt.xlabel('Observation Number')
plt.ylabel('Residual (units)')
plt.title('Observation Residuals')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()