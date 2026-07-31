# This code is for the fourth question in the seventh chapter of D.R Mashhadi's book(7-4)
import sympy as sp
import numpy as np
x1, y1, x2, y2 = sp.symbols("x1 y1 x2 y2")
x = sp.Matrix([[x1, y1, x2, y2]]).T
l = sp.Matrix ([[7.07, 7.08, 10, 10.02, np.radians(30), 0]]).T
Q_l= sp.diag(0.001**2, 0.001**2, 0.001**2, 0.001**2, ((sp.pi *0.01)/180) **2, 0.0000001**2)
p= Q_l.inv()
x0 = sp.Matrix([[5., 5., 8., 5.]]).T

l1 = sp.sqrt(x1 ** 2 + (y1 - 10) ** 2)
l2 = sp.sqrt(x1 ** 2 + y1 ** 2)
l3 = sp.sqrt(x2 ** 2 + (y2- 10  ) ** 2)
l4 = sp.sqrt(x2 ** 2 + y2 ** 2)
l5 = sp.atan2(y2,x2)
l6 = y2 - y1
f = sp.Matrix([[l1, l2, l3, l4, l5, l6]]).T

for _ in range (100):
    values = dict(zip(x, x0))
    A = f.jacobian(x).subs(values).evalf()

    dl = l - f.subs(values)
    x_cap = (((A.T @ p @ A).inv().evalf()) @ (A.T @ p @ dl).evalf()).evalf()

    if max(abs(x_cap)) < 0.0001:
        break
    x0 += x_cap
print(x0)