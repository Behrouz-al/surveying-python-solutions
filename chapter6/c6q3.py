#This code is for the third question in the sixth chapter of DR.Mashhadi's book (6-3)
import sympy as sp

a = sp.symbols("a")
x = sp.Matrix([[a]]).T
x0 = sp.Matrix([[4]]).T

x1, y1, x2, y2, x3, y3 = sp.symbols("x1  y1  x2  y2  x3  y3")
l_s = sp.Matrix([[x1, y1, x2, y2, x3, y3]]).T
l = sp.Matrix([[1, 2, 2, 3, 3, 3.5]]).T

f = sp.Matrix([
    [a * x1 - y1 ** 2],
    [a * x2 - y2 ** 2],
    [a * x3 - y3 ** 2]
])

l0 = l

for _ in range(100):
    values_x0 = dict(zip(x, x0))
    values_l0 = dict(zip(l_s, l0))
    values = values_x0 | values_l0

    A = f.jacobian(x).subs(values).evalf()
    B = f.jacobian(l_s).subs(values).evalf()
    w = f.subs(values).evalf()

    dcap = -((((A.T * ((B * B.T).inv()).evalf() * A).inv()).evalf()) * (A.T * (B * B.T).inv()).evalf() * w).evalf()
    vcap = -((B.T * (B * B.T).inv()).evalf() * (A * dcap + w)).evalf()

    if max(abs(dcap)) < 0.00001 and max(abs(vcap)) < 0.00001:
        break

    x0 += dcap
    l0 += vcap

xcap = x0
lcap = l0

print(values)