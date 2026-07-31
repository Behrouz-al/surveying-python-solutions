#This code is for the nineteenth question in the third chapter of DR.Mashhadi's book (3-19)
# read page 101 of the notebook for understanding
import sympy as sp

xp ,yp = sp.symbols(" xp yp ")
x= sp.Matrix([[xp ,yp]]).T
x0= sp.Matrix([[650,500]]).T
l= sp.Matrix([[360.5, 250.1, 223.5]]).T
l0=l

xa, ya = 300,300
xb, yb = 600,250
xc, yc = 800,400
l1= sp.sqrt( (xp-xa)**2 + (yp-ya)**2)
l2= sp.sqrt( (xp-xb)**2 + (yp-yb)**2)
l3= sp.sqrt( (xc-xp)**2 + (yp-yc)**2)

f= sp.Matrix([[l1,l2,l3]]).T
cl= sp.diag(0.05**2, 0.05**2, 0.05**2)
P=cl.inv()

for _ in range(100):
    values_x0= dict(zip(x,x0))
    A= f.jacobian(x).subs(values_x0).evalf()
    dl= l0 - f.subs(values_x0)
    xcap= (((A.T @ P @ A).inv()).evalf() @ (A.T @ P @ dl).evalf()).evalf()

    if max(abs(xcap)) < 1e-6 :
        break

    x0+=xcap

print(x0)

