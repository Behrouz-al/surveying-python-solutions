#This code is for the fourteenth question in the third chapter of DR.Mashhadi's book (3-14)
import numpy as np
import matplotlib.pyplot as plt


x_values = np.arange(-0.95, 1.05, 0.1)  # [-0.95, -0.85, ..., 0.95]
y_values = x_values.copy()  # y = x (perfect linear data)
#visit pages 92,93,94,95,96 and 97 of the notebook for better understanding
# Construct Vandermonde matrix A :20*20 (degree 19)
degree = 19
A = np.column_stack([x_values**n for n in range(degree + 1)])
#Least squares method for estimation
# Solving (A^T A) x̂ = A^T y for x̂ (coefficients)
coefficients = np.linalg.inv(A.T@A)@A.T@y_values
print("Coefficients (a_0 to a_19) using least squares:\n", coefficients)
t = np.linspace(-0.95, 0.95, 200000)
poly_vals = sum(coefficients[i] * t**i for i in range(degree + 1))
plt.plot(x_values, y_values, 'ro', label='Data(x=y)')
plt.plot(t, poly_vals, 'b-', label='Polynomial Fit (Degree 19)')
plt.title('Least squares estimation')
plt.legend()
plt.show()

print('© '*20)
# Ridge Regression (manual)
alpha = 1e-10 # Regularization strength
I = np.eye(A.shape[1])  # Identity matrix
ATA_ridge = A.T @ A + alpha * I  # A^T A + αI
ATy = A.T @ y_values  # A^T y

# Solve (A^T A + αI) a = A^T y
coefficients_ridge = np.linalg.solve(ATA_ridge, ATy)

# Evaluate polynomial
t_ridge = np.linspace(-0.95, 0.95, 1000)
poly_vals_ridge = sum(coefficients_ridge[i] * t_ridge**i for i in range(degree + 1))

# Print coefficients (a_0 should ≈ 0, a_1 ≈ 1)
print("Coefficients (a_0 to a_19):\n", coefficients_ridge)
# Plot
plt.plot(x_values, y_values, 'ro', label='Data (y = x)')
plt.plot(t_ridge, poly_vals_ridge, 'b-', label=f'Ridge Polynomial (Degree {degree}, α={alpha})')
plt.legend()
plt.xlabel('x')
plt.ylabel('y')
plt.title('Manual Ridge Regression Fit')
plt.show()



'''import numpy as np
from scipy import stats

# =============================================================================
# داده‌های مسئله
# =============================================================================

x_values = np.array([-0.95, -0.85, -0.75, -0.65, -0.55, -0.45, -0.35])
y_values = np.array([-0.95, -0.85, -0.75, -0.65, -0.55, -0.45, -0.35])

n_obs = len(x_values)  # تعداد مشاهدات اصلی = 7

# برآوردهای اولیه و انحراف معیارها
a1_prior = 1.0
a2_prior = 0.0
sigma_a1 = 0.01
sigma_a2 = 1e-6

# واریانس مرجع (فرض می‌کنیم σ₀² = 1 برای مشاهدات اصلی)
sigma_0_sq = 1.0

print("=" * 70)
print("مسئله 6-1: برآورد کمترین مربعات با قیدها و مشاهدات وزن‌دار")
print("=" * 70)

# =============================================================================
# قسمت الف: برآورد کمترین مربعات ضرایب
# =============================================================================

print("\n" + "=" * 70)
print("قسمت (الف): برآورد کمترین مربعات ضرایب")
print("=" * 70)

# -----------------------------------------------------------------------------
# روش 1: فرمول‌بندی یکپارچه (Augmented System)
# -----------------------------------------------------------------------------
# تمام مشاهدات را در یک سیستم ترکیب می‌کنیم:
# L_total = A_total * X + v
# 
# مشاهدات:
# 1. مشاهدات اصلی: y_i = a₀ + a₁x_i + a₂x_i²  (7 معادله)
# 2. قید: 0 = -a₁ + 100a₂                       (1 معادله)
# 3. مشاهده a₁: a₁_prior = a₁                   (1 معادله)
# 4. مشاهده a₂: a₂_prior = a₂                   (1 معادله)

# ماتریس طراحی A برای مشاهدات اصلی (7×3)
A_main = np.column_stack([
    np.ones(n_obs),      # ضرایب a₀
    x_values,            # ضرایب a₁
    x_values**2          # ضرایب a₂
])

# ماتریس طراحی برای قید: -a₁ + 100a₂ = 0 (1×3)
A_constraint = np.array([[0, -1, 100]])

# ماتریس طراحی برای مشاهدات پارامترها (2×3)
# a₁ = a₁_prior  → [0, 1, 0]
# a₂ = a₂_prior  → [0, 0, 1]
A_prior = np.array([
    [0, 1, 0],  # برای a₁
    [0, 0, 1]   # برای a₂
])

# ماتریس طراحی کل (10×3)
A_total = np.vstack([A_main, A_constraint, A_prior])

# بردار مشاهدات کل (10×1)
L_total = np.concatenate([
    y_values,           # 7 مشاهده اصلی
    [0],                # قید (مقدار صفر)
    [a1_prior],         # مشاهده a₁
    [a2_prior]          # مشاهده a₂
])

print("\nماتریس طراحی A_total (10×3):")
print(A_total)
print(f"\nبردار مشاهدات L_total (10×1):\n{L_total}")

# -----------------------------------------------------------------------------
# محاسبه ماتریس وزن
# -----------------------------------------------------------------------------
# وزن = σ₀² / σᵢ²
# 
# برای مشاهدات اصلی: فرض می‌کنیم σ = 0.01 (مثل σ_a1)
# بنابراین وزن = 1 (چون σ₀² = σ² برای مشاهدات اصلی)

sigma_obs = 0.01  # انحراف معیار مشاهدات اصلی

# وزن‌ها
w_main = (sigma_obs**2) / (sigma_obs**2)  # = 1
w_constraint = 1e10  # وزن بسیار بالا برای قید (constraint باید دقیق برقرار شود)
w_a1 = (sigma_obs**2) / (sigma_a1**2)     # = 0.01²/0.01² = 1
w_a2 = (sigma_obs**2) / (sigma_a2**2)     # = 0.01²/(10⁻⁶)² = 10⁸

print("\n" + "-" * 50)
print("محاسبه وزن‌ها:")
print("-" * 50)
print(f"وزن مشاهدات اصلی: {w_main}")
print(f"وزن قید: {w_constraint:.2e}")
print(f"وزن a₁: {w_a1}")
print(f"وزن a₂: {w_a2:.2e}")

# ماتریس وزن قطری (10×10)
weights = np.concatenate([
    np.ones(n_obs) * w_main,  # 7 مشاهده اصلی
    [w_constraint],           # قید
    [w_a1],                   # a₁
    [w_a2]                    # a₂
])

P = np.diag(weights)

print("\nماتریس وزن P (قطر اصلی):")
print(f"[{w_main}, {w_main}, {w_main}, {w_main}, {w_main}, {w_main}, {w_main}, {w_constraint:.0e}, {w_a1}, {w_a2:.0e}]")

# -----------------------------------------------------------------------------
# حل کمترین مربعات وزن‌دار
# -----------------------------------------------------------------------------
# X̂ = (AᵀPA)⁻¹ AᵀPL

N = A_total.T @ P @ A_total  # ماتریس نرمال (3×3)
n = A_total.T @ P @ L_total  # بردار نرمال (3×1)

print("\n" + "-" * 50)
print("ماتریس نرمال N = AᵀPA:")
print("-" * 50)
print(N)

# معکوس ماتریس نرمال (ماتریس کوواریانس ضرایب)
Q_xx = np.linalg.inv(N)

print("\nماتریس کوواریانس ضرایب Q_xx = N⁻¹:")
print(Q_xx)

# برآورد پارامترها
X_hat = Q_xx @ n

print("\n" + "=" * 50)
print("نتایج برآورد کمترین مربعات:")
print("=" * 50)
print(f"\nâ₀ = {X_hat[0]:.10f}")
print(f"â₁ = {X_hat[1]:.10f}")
print(f"â₂ = {X_hat[2]:.10f}")

# بررسی قید
constraint_check = -X_hat[1] + 100 * X_hat[2]
print(f"\nبررسی قید (-a₁ + 100a₂): {constraint_check:.2e} (باید ≈ 0 باشد)")
print(f"نسبت a₂/a₁ = {X_hat[2]/X_hat[1]:.6f} (باید ≈ 0.01 باشد)")

# -----------------------------------------------------------------------------
# محاسبه باقیمانده‌ها و واریانس پسین
# -----------------------------------------------------------------------------
# v = AX̂ - L
v = A_total @ X_hat - L_total

print("\n" + "-" * 50)
print("باقیمانده‌ها (v):")
print("-" * 50)
for i in range(n_obs):
    print(f"v_{i+1} (مشاهده {i+1}): {v[i]:.6e}")
print(f"v_قید: {v[n_obs]:.6e}")
print(f"v_a₁: {v[n_obs+1]:.6e}")
print(f"v_a₂: {v[n_obs+2]:.6e}")

# درجه آزادی = تعداد مشاهدات - تعداد پارامترها
n_params = 3
n_total_obs = len(L_total)
dof = n_total_obs - n_params  # 10 - 3 = 7

# واریانس پسین
vTPv = v.T @ P @ v
sigma_0_hat_sq = vTPv / dof

print(f"\n" + "-" * 50)
print("واریانس پسین:")
print("-" * 50)
print(f"vᵀPv = {vTPv:.6e}")
print(f"درجه آزادی (r) = {dof}")
print(f"σ̂₀² = vᵀPv/r = {sigma_0_hat_sq:.6e}")
print(f"σ̂₀ = {np.sqrt(sigma_0_hat_sq):.6e}")

# انحراف معیار پارامترها
sigma_params = np.sqrt(np.diag(Q_xx) * sigma_0_hat_sq)
print(f"\n" + "-" * 50)
print("انحراف معیار پارامترها:")
print("-" * 50)
print(f"σ(â₀) = {sigma_params[0]:.6e}")
print(f"σ(â₁) = {sigma_params[1]:.6e}")
print(f"σ(â₂) = {sigma_params[2]:.6e}")

# =============================================================================
# قسمت ب: آزمون واریانس فاکتور ثانویه در سطح اطمینان 95%
# =============================================================================

print("\n" + "=" * 70)
print("قسمت (ب): آزمون واریانس فاکتور ثانویه (Chi-Square Test)")
print("=" * 70)

# آزمون فرض:
# H₀: σ² = σ₀² (واریانس پیشین صحیح است)
# H₁: σ² ≠ σ₀² 
#
# آماره آزمون: χ² = vᵀPv / σ₀² ~ χ²(r)
# یا معادل: χ² = r × σ̂₀² / σ₀²

alpha = 0.05  # سطح معناداری
sigma_0_sq_prior = sigma_obs**2  # واریانس پیشین فرض شده

# آماره آزمون
chi_sq_stat = vTPv / sigma_0_sq_prior

# مقادیر بحرانی
chi_sq_lower = stats.chi2.ppf(alpha/2, dof)
chi_sq_upper = stats.chi2.ppf(1 - alpha/2, dof)

print(f"\nفرض صفر H₀: σ² = σ₀² = {sigma_0_sq_prior}")
print(f"فرض مقابل H₁: σ² ≠ σ₀²")
print(f"\nسطح اطمینان: {(1-alpha)*100}%")
print(f"درجه آزادی: {dof}")

print(f"\n" + "-" * 50)
print("نتایج آزمون:")
print("-" * 50)
print(f"آماره آزمون χ² = vᵀPv/σ₀² = {chi_sq_stat:.4f}")
print(f"χ²_{{{alpha/2}, {dof}}} = {chi_sq_lower:.4f}")
print(f"χ²_{{{1-alpha/2}, {dof}}} = {chi_sq_upper:.4f}")

print(f"\nناحیه پذیرش: [{chi_sq_lower:.4f}, {chi_sq_upper:.4f}]")

if chi_sq_lower <= chi_sq_stat <= chi_sq_upper:
    print(f"\n✓ نتیجه: آماره آزمون در ناحیه پذیرش قرار دارد.")
    print(f"  فرض صفر رد نمی‌شود: واریانس فاکتور ثانویه قابل قبول است.")
else:
    print(f"\n✗ نتیجه: آماره آزمون در ناحیه پذیرش قرار ندارد.")'''

'''import numpy as np
from scipy import stats

# -----------------------------
# داده‌ها
# -----------------------------
x = np.array([-0.95, -0.85, -0.75, -0.65, -0.55, -0.45, -0.35])
y = np.array([-0.95, -0.85, -0.75, -0.65, -0.55, -0.45, -0.35])

n = len(x)

# -----------------------------
# ماتریس طراحی
# -----------------------------
A_main = np.column_stack([np.ones(n), x, x**2])
A_constraint = np.array([[0, -1, 100]])
A_prior = np.array([[0, 1, 0],
                    [0, 0, 1]])

A = np.vstack([A_main, A_constraint, A_prior])

L = np.concatenate([y, [0], [1], [0]])

# -----------------------------
# ماتریس وزن
# -----------------------------
w_main = np.ones(n)
w_constraint = np.array([1e10])
w_a1 = np.array([1])
w_a2 = np.array([1e8])

P = np.diag(np.concatenate([w_main, w_constraint, w_a1, w_a2]))

# -----------------------------
# حل LS وزن‌دار
# -----------------------------
N = A.T @ P @ A
n_vec = A.T @ P @ L

x_hat = np.linalg.inv(N) @ n_vec

a0, a1, a2 = x_hat

print("Estimated parameters:")
print(f"a0 = {a0:.10f}")
print(f"a1 = {a1:.10f}")
print(f"a2 = {a2:.10f}")

print("\nConstraint check:")
print(f"100*a2 - a1 = {100*a2 - a1:.2e}")
'''