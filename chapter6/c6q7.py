#This code is for the seventh question in the sixth chapter of DR.Mashhadi's book (6-7)
import sympy as sp

xo, yo, r = sp.symbols("xo yo r")
x_s = sp.Matrix([[xo, yo, r]]).T

x1, y1, x2, y2, x3, y3, x4, y4 = sp.symbols("x1 y1 x2 y2 x3 y3 x4 y4")
l_s = sp.Matrix([[x1, y1, x2, y2, x3, y3, x4, y4]]).T

l = sp.Matrix([[4, 4, 1, 4, 4, 2, 3, 1]]).T

f = sp.Matrix([[(x1 - xo) ** 2 + (y1 - yo) ** 2 - r ** 2],
               [(x2 - xo) ** 2 + (y2 - yo) ** 2 - r ** 2],
               [(x3 - xo) ** 2 + (y3 - yo) ** 2 - r ** 2],
               [(x4 - xo) ** 2 + (y4 - yo) ** 2 - r ** 2]])

x0 = sp.Matrix([[2.5, 3, sp.sqrt(3.25)]]).T
l0 = l

for i in range(100):
    value_x0 = dict(zip(x_s, x0))
    value_l0 = dict(zip(l_s, l0))
    values = value_x0 | value_l0

    A = f.jacobian(x_s).subs(values).evalf()
    B = f.jacobian(l_s).subs(values).evalf()
    w = f.subs(values).evalf()

    dcap = -((((A.T * ((B * B.T).inv()).evalf() * A).inv()).evalf()) * (A.T * (B * B.T).inv()).evalf() * w).evalf()
    vcap = -((B.T * (B * B.T).inv()).evalf() * (A * dcap + w)).evalf()

    if max(abs(dcap)) < 0.0001 and max(abs(vcap)) < 0.0001:
        break

    x0 += dcap
    l0 += vcap

xcap = x0
lcap = l0

# print(f"xcap = {xcap}\nlcap = {lcap}")
print(values)