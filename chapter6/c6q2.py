#This code is for the second question in the sixth chapter of DR.Mashhadi's book (6-2)
import sympy as sp


a , b , c = sp.symbols("a b c ")
x = sp.Matrix([[a , b ,c ]]).T
x0 = sp.Matrix([[1, 1 , -1]]).T


x1, y1 ,z1 , x2 , y2 , z2 , x3 , y3 , z3,x4 , y4 , z4 = sp.symbols("x1 y1 z1  x2  y2  z2  x3  y3  z3 x4 y4 z4 ")
l_s = sp.Matrix([[x1, y1 ,z1 , x2 , y2 , z2 , x3 , y3 , z3,x4 , y4 , z4]]).T
l = sp.Matrix([[1.1 ,-1 ,0.9 ,-2 ,2 ,1 ,2 ,-2 ,1 ,-1.1 ,1 ,0.9]]).T


f = sp.Matrix([
    [a*x1 + b*y1 + c*z1 + 1],
    [a*x2 + b*y2 + c*z2 + 1],
    [a*x3 + b*y3 + c*z3 + 1],
    [a*x4 + b*y4 + c*z4 + 1]
])


l0 = l

for _ in range(100):
    values_x0 = dict(zip(x,x0))
    values_l0 = dict(zip(l_s,l0))
    values = values_x0 | values_l0

    A = f.jacobian(x).subs(values).evalf()
    B = f.jacobian(l_s).subs(values).evalf()
    w= f.subs(values).evalf()


    dcap = -((((A.T*((B*B.T).inv()).evalf()*A).inv()).evalf())*(A.T*(B*B.T).inv()).evalf()*w).evalf()
    vcap = -((B.T*(B*B.T).inv()).evalf()*(A*dcap + w)).evalf()

    if max(abs(dcap)) < 0.00001 and max(abs(vcap)) < 0.00001 :
        break

    x0 += dcap
    l0 += vcap


xcap = x0
lcap = l0

print(values)
