#This code is for the fifth question in the third chapter of DR.Mashhadi's book (3-5)
import sympy as sp

l = sp.Matrix([[1000.19, 1000.40, 1000.50, 1000.28]]).T # in meters
std_devs_cm = [0.12, 0.13, 0.14, 0.15]
variances_m2 = [s**2 / 10000 for s in std_devs_cm]  # cm to m
P = sp.diag(*[1 / v for v in variances_m2])
Q = P.inv()  #covariance matrix of Observation
A = sp.Matrix([[1, 1, 1, 1]]).T
x_cap = ((A.T * P * A).inv() * A.T * P * l).evalf()
v_cap = (A * x_cap - l).evalf()
c_xcap = (A.T * P * A).inv().evalf()
std_x = sp.sqrt(c_xcap[0]).evalf()
df = 4 - 1
factor_variance = ((v_cap.T * Q * v_cap)[0] / df).evalf()
print(f"Adjusted unknown (x̂): {x_cap[0]} meters")
print(f"Unweighted average of observations: {(sum(l) / 4).evalf()} meters")
print("Residuals (v):")
print(v_cap)
print(f"Covariance of the unknowns: {c_xcap[0]} m^2 ")
print(f"Standard deviation of of the unknowns: {std_x} meters")
print(f"APosterior variance factor : {factor_variance}")

