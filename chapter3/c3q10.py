#This code is for the tenth question in the third chapter of DR.Mashhadi's book (3-10)
import numpy as np
import matplotlib.pyplot as plt
# Measurements (missile position at t=1,2,...,10)
l = np.array([109.4, 187.5, 267.5, 331.9, 386.1, 428.4, 452.2, 498.1, 512.3, 513.0]).reshape(-1, 1)

# Design matrix A: [1, t, -0.5*t^2]
t = np.arange(1, 11).reshape(-1, 1)
A = np.hstack([np.ones_like(t), t, -0.5 * t**2])

# Weight matrix P (σ = 8m → P = 1/σ² * I)
sigma = 8
P = (1 / sigma**2) * np.eye(len(t))

# Least squares solution
x_cap = np.linalg.inv(A.T @ P @ A) @ A.T @ P @ l
print("Estimated coefficients (m1, m2, m3):", x_cap.flatten())
print('⇎ '*20)
#comparison of the estimated curve with the true curve
m_true = np.array([10, 100, 9.8]).reshape(-1, 1)  # True coefficients
print("true coefficients:", m_true.flatten())
y_true = A @ m_true  # True curve values at t=1,2,...,10
y_pred = A @ x_cap  # Predicted curve from the least squares


# Create a finer time grid for smooth curves
t_fine = np.linspace(1, 10, 100)  # 100 points between t=1 and t=10
A_fine = np.hstack([np.ones_like(t_fine.reshape(-1, 1)),
                    t_fine.reshape(-1, 1),
                    -0.5 * t_fine.reshape(-1, 1)**2])

y_true_fine = A_fine @ m_true  # True curve (smooth)
y_pred_fine = A_fine @ x_cap   # Estimated curve (smooth)

# Plot
plt.figure(figsize=(10, 6))
plt.scatter(t, l, color='black', label='Noisy Measurements (l)', zorder=3)
plt.plot(t_fine, y_true_fine, 'r-', label='True Curve: $y=10 + 100t - 4.9t^2$', linewidth=2)
plt.plot(t_fine, y_pred_fine, 'b--', label=f'Estimated Curve: $y={x_cap[0,0]:.1f} + {x_cap[1,0]:.1f}t - {0.5*x_cap[2,0]:.1f}t^2$', linewidth=2)
plt.xlabel('Time (t)')
plt.ylabel('Position (y)')
plt.title("True vs. Estimated Trajectory (Noise: $sigma=8$)")
plt.savefig("trajectory_fit.png", dpi=300)  # Save high-res image
plt.legend()
plt.grid(True)
plt.show()