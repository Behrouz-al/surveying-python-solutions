import sympy as sp

x1, x2, y2 = sp.symbols("x1  x2  y2")
x = sp.Matrix([[x1, x2, y2]]).T
x0 = sp.Matrix([[10, 4, 2]]).T

l = sp.Matrix([[10.1, 5.1, 4, 10, 4, 2]]).T
l0 = l
xa = 0
ya = 2
xb = 0
yb = 5
y1 = 5
g1 = sp.sqrt((x1 - xb) ** 2 + (y1 - yb) ** 2)
g2 = sp.sqrt((x2 - xb) ** 2 + (y2 - yb) ** 2)
g3 = sp.sqrt((x2 - xa) ** 2 + (y2 - ya) ** 2)

f = sp.Matrix([
    [g1, g2, g3, x1, x2, y2]
]).T

P = sp.diag(1, 1, 1, 100, 100, 100)

for _ in range(100):
    values_x0 = dict(zip(x, x0))
    A = f.jacobian(x).subs(values_x0).evalf()
    dl = l0 - f.subs(values_x0)
    xcap = (((A.T * P * A).inv()).evalf() * ((A.T * P * dl)).evalf()).evalf()

    if max(abs(xcap)) < 0.00001:
        break

    x0 += xcap

print(x0)