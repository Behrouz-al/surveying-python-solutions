# This code is for the first question in the seventh chapter of D.R Mashhadi's book(7-1)
import sympy as sp
x1, x2 , y2 = sp.symbols("x1 x2 y2")
x= sp.Matrix([[x1, x2 , y2]]).T
l= sp.Matrix([[10.1, 5.1, 4. , 0 ]]).T
x0= sp.Matrix([[10.1, 5., 2.]]).T

l1=sp.sqrt( x1**2)
l2=sp.sqrt(x2**2 + (y2-5)**2)
l3=sp.sqrt(x2**2 + (y2-2)**2)
l4= (5 * x2)/x1 - y2

f= sp.Matrix([[ l1, l2, l3, l4 ]]).T

for _ in range(120):
    values= dict(zip(x, x0))
    A=f.jacobian(x).subs(values).evalf()

    dl = l - f.subs(values)
    x_cap = (((A.T  @ A).inv().evalf()) @ (A.T @ dl).evalf()).evalf()
    if max(abs(x_cap)) < 0.0001:
        break
    x0 += x_cap
print(x0)