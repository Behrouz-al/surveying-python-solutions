import sympy as sp
from math import pi

x1, y1, x2, y2 = sp.symbols("x1  y1  x2  y2")
x = sp.Matrix([[x1, y1, x2, y2]]).T
x0 = sp.Matrix([[5, 5, 8, 5]]).T

l = sp.Matrix([[7.07, 7.08, 10, 10.02, (30 * pi) / 180, 5, 5, 8.7, 5]]).T
cl = sp.diag((0.01) ** 2, (0.01) ** 2, (0.01) ** 2, (0.01) ** 2, ((0.01 * pi) / 180) ** 2, (0.2) ** 2, (0.2) ** 2,
             (0.2) ** 2, (0.2) ** 2)
P = cl.inv()

XA = 0
XB = 0
YA = 10
YB = 0

f = sp.Matrix([[
    sp.sqrt((x1 - XA) ** 2 + (y1 - YA) ** 2),
    sp.sqrt((x1 - XB) ** 2 + (y1 - YB) ** 2),
    sp.sqrt((x2 - XA) ** 2 + (y2 - YA) ** 2),
    sp.sqrt((x2 - XB) ** 2 + (y2 - YB) ** 2),
    sp.atan2((y2), (x2)),
    x1,
    y1,
    x2,
    y2
]]).T
l0 = l

for _ in range(1):
    values_x0 = dict(zip(x, x0))
    A = f.jacobian(x).subs(values_x0)
    print("A : \n", A.evalf())
    dl = l0 - f.subs(values_x0)
    xcap = ((((A.T * P * A).inv()).evalf()) * ((A.T * P * dl)).evalf()).evalf()
    if max(abs(xcap)) < 0.00001:
        break

    x0 += xcap

print(x0)
