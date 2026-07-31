#This code is for the first question in the sixth chapter of DR.Mashhadi's book (6-1)
import sympy as sp

a, b = sp.symbols("a b")
x_v = sp.Matrix([[a, b]]).T
x0 = sp.Matrix([[1.1, 2.1]]).T

x1_1, x2_1, y1_1, y2_1, x1_2, x2_2, y1_2, y2_2, x1_3, x2_3, y1_3, y2_3 = sp.symbols(
    "x1_1 x2_1 y1_1 y2_1 x1_2 x2_2  y1_2  y2_2 x1_3  x2_3  y1_3  y2_3")
l_s = sp.Matrix([[x1_1, x2_1, y1_1, y2_1, x1_2, x2_2, y1_2, y2_2, x1_3, x2_3, y1_3, y2_3]]).T
l = sp.Matrix([[0, 1, -2.1, 1.1, 1, 0, 1, 2, 1, 1, -0.9, 2.8]]).T

f = sp.Matrix([
    [-y1_1 + a * x1_1 - b * x2_1],
    [-y2_1 + b * x1_1 + a * x2_1],
    [-y1_2 + a * x1_2 - b * x2_2],
    [-y2_2 + b * x1_2 + a * x2_2],
    [-y1_3 + a * x1_3 - b * x2_3],
    [-y2_3 + b * x1_3 + a * x2_3]
])

l0 = l

for _ in range(100):

    values_x0 = dict(zip(x_v, x0))
    values_l0 = dict(zip(l_s, l0))
    values = values_x0 | values_l0

    A = f.jacobian(x_v).subs(values).evalf()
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