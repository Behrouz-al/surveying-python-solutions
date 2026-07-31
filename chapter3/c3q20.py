#This code is for the twentieth question in the third chapter of DR.Mashhadi's book (3-20)
#for further clarifications, read page 102 of the notebook.
import sympy as sp
from math import pi
xp, yp= sp.symbols("xp yp")
x= sp.Matrix([[xp, yp]]).T
x0=sp.Matrix([[19.32,29]]).T

l= sp.Matrix([[(120*pi)/180, ((57+40/60)*pi)/180]]).T
l0=l

xa, ya = 2. ,  19.32
xb, yb = 2. ,   2.
xc, yc= 19.32 , 2.

l1= pi - sp.atan2(xp-xa,xc-xb)
l2= sp.atan2(yp-yc,xc-xb)

f= sp.Matrix([[l1,l2]]).T

for _ in range(100):
    values_x0=dict(zip(x,x0))
    A = f.jacobian(x).subs(values_x0).evalf()
    dl = l0 - f.subs(values_x0)
    xcap= (((A.T @ A ).inv()).evalf() @ (A.T @ dl).evalf()).evalf()

    if max(abs(xcap))< 1e-6:
        break

    x0+=xcap
print(x0)
