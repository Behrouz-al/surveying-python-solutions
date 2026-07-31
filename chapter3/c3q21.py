#This code is for the twenty-first question in the third chapter of DR.Mashhadi's book (3-21)
import sympy as sp
from sympy import pi
import numpy as np

xb, yb, xc = sp.symbols("xb yb xc")
x = sp.Matrix([[xb, yb, xc]]).T
x0= sp.Matrix([[500,499*np.tan(np.radians(60)),1000]]).T

xa, ya = 0, 0
yc = 0

l = sp.Matrix([[(59 + 59/60 + 58/3600)*sp.pi/180,
                (59 + 59/60 + 51/3600)*sp.pi/180,
                (59 + 59/60 + 54/3600)*sp.pi/180,
                1000]]).T
l0 = l

l1 = sp.atan(yb/xb)
l2 = -(sp.atan(yb/xb)+sp.atan(yb / (xc - xb)))+sp.pi
l3 = sp.atan(yb / (xc - xb))
l4 = xc

f = sp.Matrix([[l1, l2 , l3, l4]]).T

cl = sp.diag(((5 / 3600) * (pi / 180))**2,((5 / 3600) * (pi / 180))**2,((5 / 3600) * (pi / 180))**2,0.05**2)
P = cl.inv()

for _ in range(100):
    values_x0 = dict(zip(x, x0))
    A = f.jacobian(x).subs(values_x0).evalf()
    dl = l - f.subs(values_x0).evalf()
    xcap = ((A.T * P * A).inv().evalf()) * ((A.T * P * dl).evalf())

    if max(abs(xcap)) < 1e-6:
        break

    x0 += xcap

print("Estimated coordinates:\n", x0)