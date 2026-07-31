# This code is for the second question in the seventh chapter of D.R Mashhadi's book(7-2)
import sympy as sp
import numpy as np
xp , yp = sp.symbols(" xp yp ")
x= sp.Matrix([[ xp , yp ]]).T
l= sp.Matrix([[ np.radians(120), np.radians(57+40/60), 0 ]]).T
x0=sp.Matrix([[19.32, 29.]]).T

l1= sp.pi - sp.atan2(xp- 2., yp - 19.32)
l2= sp.atan2( yp- 2., 19.32-2)
l3= 19.32 - xp
f= sp.Matrix([[l1,l2,l3]]).T
for _ in range (100):
    values=dict(zip(x, x0))
    A=f.jacobian(x).subs(values).evalf()

    dl= l - f.subs(values)
    x_cap = (((A.T  @ A).inv().evalf()) @ (A.T * dl).evalf()).evalf()
    if max(abs(x_cap)) < 0.0001:
        break
    x0 += x_cap
print(x0)