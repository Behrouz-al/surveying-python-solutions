import sympy as sp
from math import pi

xa, ya, xb, yb, xp, yp = sp.symbols("xa  ya  xb  yb  xp  yp")
x = sp.Matrix([[xa, ya, xb, yb, xp, yp]]).T
x0 = sp.Matrix([[1000, 1000, 1485.253, 879.462, 1101.177, 648.181]]).T

l = sp.Matrix(
    [[((60 + 20 / 3600) * pi) / 180, ((45 + 20 / 3600) * pi) / 180, (((75 + 6 / 3600) * pi) / 180), 448.330, 1000, 1000,
      1485.253, 879.462, 1101.177, 648.181]]).T

l0 = l

g1 = (pi - sp.atan2(xb - xa, ya - yb)) - (sp.atan2(xp - xa, yp - ya))
g2 = (2 * pi - sp.atan2(xb - xp, yp - yb)) - (2 * pi - sp.atan2(xb - xa, ya - yb))
g3 = (pi + sp.atan2(xp - xa, yp - ya)) - (pi - sp.atan2(xb - xp, yp - yb))
g4 = sp.sqrt((xb - xp) ** 2 + (yp - yb) ** 2)

f = sp.Matrix([[g1, g2, g3, g4, xa, ya, xb, yb, xp, yp]]).T

cl = sp.diag((((10 / 3600) * pi) / 180) ** 2, (((10 / 3600) * pi) / 180) ** 2, (((10 / 3600) * pi) / 180) ** 2,
             (0.002) ** 2, 3.132e-5, 1.642e-5, 1.212e-4, 1.139e-4, 3.132e-1, 2.04e-1)
P = cl.inv()

for _ in range(100):
    value_x0 = dict(zip(x, x0))
    A = f.jacobian(x).subs(value_x0).evalf()
    dl = l0 - f.subs(value_x0)
    xcap = ((((A.T * P * A).inv()).evalf()) * (((A.T * P * dl))).evalf()).evalf()

    if max(abs(xcap)) < 0.00001:
        break

    x0 += xcap

print(x0)