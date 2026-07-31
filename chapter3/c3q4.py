#This code is for the fourth question in the third chapter of DR.Mashhadi's book (3-4)
import sympy as sp

lo = sp.Matrix([[
    45 + 27/60 + 20/3600,
    45 + 27/60 + 24/3600,
    45 + 27/60 + 23/3600
]]).T
std_devs = [6.0, 9.0, 3.0]
P = sp.diag(*[1 / (s**2) for s in std_devs])
x = sp.symbols('x')
xs=sp.Matrix([x])
f = sp.Matrix([[x, x, x]]).T
A = f.jacobian(xs)
x_cap = ((A.T @ P @ A).inv() @ A.T @ P @ lo).evalf()
c_xcap = (A.T @ P @ A).inv().evalf()
std_x = sp.sqrt(c_xcap[0]).evalf()
print(f"Adjusted angle (x̂): {x_cap[0]} degrees")
print(f"Variance of x̂: {c_xcap[0]} ")
print(f"Standard deviation of x̂: {std_x} degrees")

