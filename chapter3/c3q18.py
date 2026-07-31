#This code is for the eighteenth question in the third chapter of DR.Mashhadi's book (3-18)
import sympy as sp

# Unknown parameters
a, b = sp.symbols("a b")
x = sp.Matrix([[a, b]]).T


lo = sp.Matrix([[451.211, 344.368, 1171.274, 393.156, 720.064, 326.908]]).T  #observed
T0 = sp.Matrix([[451.215, 344.373, 1171.285, 393.158, 720.072, 326.914]]).T  # true

A = sp.Matrix([[1, li] for li in lo])  # Each row: [1, l_i]

# Observation misclosures (dl = T0 - f(x0))
# Since f = a + b * l → model is T = f(l), so residual = T - f(l)
# Hence, dl = T0 - A * x0

x_hat = ((A.T @ A).inv() @ A.T @ T0).evalf()

print("Estimated [a, b]:")
print(x_hat)
