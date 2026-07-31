#This code is for the seventh question in the third chapter of DR.Mashhadi's book (3-7)
import numpy as np



l = np.matrix([25.42 + 98., 10.34, 35.2 + 98., -15.54, 21.32, 4.82, 31.02 + 98., -26.11]).T

A = np.matrix([
    [1, 0, 0, 0],
    [-1, 1, 0, 0],
    [0, 0, 0, 1],
    [0, 1, 0, 0],
    [-1, 0, 1, 0],
    [0, 1, -1, 0],
    [0, 0, -1, 1],
    [0, 1, 0, -1]
])


s = 0.1 * np.sqrt(2)  # σ * √n ==> σ * √2
c_l = pow(s, 2) * np.eye(8, 8)
P = np.linalg.inv(c_l)

# estimation of the unknown gravitational accelerations
x_cap1 = np.linalg.inv(A.T @ P @ A) @ A.T @ P @ l
print("Estimation of the unknown gravitational accelerations B, C, D, and E while considering the weight matrix:")
print(x_cap1)
# Estimation of the residuals vector
v_cap = A @ x_cap1 - l
print("Estimation of the residuals vector:")
print(v_cap)
l_cap = l + v_cap
C_x_cap = np.linalg.inv(A.T @ P @ A)
print('Behrouz')
print("The covariance matrix of the unknowns:" )
print(C_x_cap)
C_l_cap = A @ C_x_cap @ A.T
df = 8 - 4
factor_variance = (v_cap.T @ P @ v_cap) / df
print(f"the factor of angle_variance is: {factor_variance}")