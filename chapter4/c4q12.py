#This code is for the twelfth  question in the fourth chapter of DR.Mashhadi's book (4-12)
import numpy as np
# this question is a bit tricky, for better understanding, read the pdf in the depository.
l = np.array([1.1, 0.9, 1., np.radians(60)])  # Shape (4,)

for i in range(1000):
    # Jacobian (row vector, shape (1, 4))
    B = np.array([[
        -2 * l[0] + 2 * l[2] * np.cos(l[3]),  # ∂w/∂l0
        2 * l[1],                              # ∂w/∂l1
        -2 * l[2] + 2 * l[0] * np.cos(l[3]),  # ∂w/∂l2
        -2 * l[0] * l[2] * np.sin(l[3])       # ∂w/∂l3
    ]])  # Shape (1, 4)

    w = l[1]**2 - l[0]**2 - l[2]**2 + 2 * l[0] * l[2] * np.cos(l[3])  # Scalar

    # Compute v_cap (shape (4, 1))
    v_cap = -B.T * (1.0 / (B @ B.T)) * w  # B @ B.T is scalar; B.T is (4, 1)

    if np.all(np.abs(v_cap) < 0.001):
        print(f"Converged after {i+1} iterations. l_cap:\n{l}")
        break

    l = l + v_cap.flatten()  # Update l (flatten to match shape (4,))
