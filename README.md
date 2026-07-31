## Acknowledgments

The exercises implemented in this repository are based on the textbook:

**[Least Square Adjustments and Hypothesis Testing ]**  
by Professor [Masoud Mashhadi Hossainali]

This repository was created independently for educational purposes to demonstrate Python implementations of the concepts presented in the book.
# Least-Squares Adjustment for Geodesy and Surveying

A collection of Python examples for learning and applying **least-squares adjustment** to geodetic and surveying problems. The scripts demonstrate several mathematical models, including parametric adjustment, condition equations, nonlinear iterative adjustment, the combined (Gauss–Helmert) model, weighted observations, stochastic constraints, and accuracy assessment.

The examples are mainly organized by chapter and question number from Dr. Mashhadi's adjustment-computations material:

- `c3q10.py` means Chapter 3, Question 10.
- `c4q12.py` means Chapter 4, Question 12.
- `midterm1400_s1.py` is a separate exam example.

> [!IMPORTANT]
> This is an educational code collection, not a production surveying package. Most data are embedded directly in the scripts, units vary by problem, and a few files contain explicit notes that their formulation or results need review. Validate the observation equations, units, stochastic model, datum, and numerical results before using a script for engineering work.

## Topics Covered

- Weighted and unweighted least squares
- Parametric/observation-equation models
- Condition-equation adjustment
- Combined Gauss–Helmert adjustment
- Linear and nonlinear mathematical models
- Iterative linearization using Jacobian matrices
- Leveling-network adjustment
- Angle, distance, coordinate, and gravity-difference observations
- Coordinate determination and trilateration
- Polynomial fitting and ridge regularization
- Covariance matrices, residuals, and standard deviations
- A-posteriori variance factors and chi-square testing
- Stochastic constraints and prior coordinate observations
- Error propagation for derived quantities

## Mathematical Models

### 1. Parametric Model

In the linear observation-equation model,

```text
l + v = A x
```

where:

- `l` is the observation vector.
- `v` is the residual/correction vector.
- `A` is the design matrix.
- `x` is the unknown-parameter vector.
- `P = C_l^-1` is the weight matrix when `C_l` is the observation covariance matrix.

The weighted least-squares estimate is

```text
x_hat = (A.T P A)^-1 A.T P l
v_hat = A x_hat - l
C_x_hat = sigma_0^2 (A.T P A)^-1
```

For a nonlinear model `l = f(x) + v`, the scripts linearize `f` at an approximate solution `x0`, solve for `delta_x`, update `x0`, and repeat until the corrections are sufficiently small.

Representative files: `c3q4.py`, `c3q5.py`, `c3q15.py`, `c3q19.py`, `c3q21.py`, and the Chapter 7 scripts.

### 2. Condition Model

When the adjusted observations must satisfy conditions,

```text
g(l_hat) = 0
```

a linearized form uses the condition matrix `B` and misclosure `w`:

```text
B v + w = 0
v_hat = -Q_l B.T (B Q_l B.T)^-1 w
```

where `Q_l = P^-1`. These examples are useful for angle closures, equal-observation constraints, and leveling-loop conditions.

Representative files: all `c4q*.py` scripts.

### 3. Combined / Gauss–Helmert Model

When both observations and unknown parameters occur in the functional model,

```text
f(x, l) = 0
```

the model is linearized with

```text
A = partial(f) / partial(x)
B = partial(f) / partial(l)
w = f(x0, l0)
```

The scripts iteratively estimate parameter corrections and observation residuals. This approach is demonstrated for coordinate transformations, plane fitting, curve fitting, circle fitting, and a leveling network.

Representative files: `c6q1.py`, `c6q2.py`, `c6q3.py`, `c6q7.py`, and `Makhzan.py`.

### 4. Weighted Observations and Stochastic Constraints

Several examples build diagonal covariance or weight matrices from standard deviations, distances, nominal instrument accuracy, or prior parameter/coordinate uncertainties. Chapter 8 demonstrates adding approximate coordinates as observations with their own weights.

Representative files: `c3q8.py`, `c7q4.py`, `c8q1.py`, `c8q2.py`, `c8q3.py`, and `s6_ex.py`.

## Requirements

- Python 3.9 or newer is recommended.
- [NumPy](https://numpy.org/) for numerical matrix operations.
- [SymPy](https://www.sympy.org/) for symbolic observation equations and Jacobians.
- [Matplotlib](https://matplotlib.org/) for plots.
- [SciPy](https://scipy.org/) for statistical tests in the extended examples.

Create a virtual environment and install the dependencies:

```bash
python -m venv .venv
```

On Linux or macOS:

```bash
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install numpy sympy matplotlib scipy
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install numpy sympy matplotlib scipy
```

## Running the Examples

Every file is a standalone script. Run it from the repository root:

```bash
python c3q5.py
```

Examples:

```bash
# Weighted mean and uncertainty
python c3q5.py

# Weighted leveling-network adjustment and residual plot
python c3q15.py

# Nonlinear coordinate determination from distances
python c3q19.py

# Nonlinear condition-equation adjustment
python c4q12.py

# Combined-model circle fitting
python c6q7.py

# Weighted nonlinear network with prior coordinates
python c8q2.py
```

Scripts using Matplotlib open a plot window. `c3q10.py` also writes `trajectory_fit.png` in the current directory. In a headless environment, set a noninteractive backend before running a plotting example:

```bash
MPLBACKEND=Agg python c3q10.py
```

## Script Guide

### Chapter 3 — Parametric and Observation-Equation Models

| Script | Main example | Model/features |
| --- | --- | --- |
| `c3q4.py` | Adjustment of repeated angle observations | Weighted linear parametric model; variance and standard deviation |
| `c3q5.py` | Adjustment of repeated distance observations | Weighted mean; residuals; covariance; a-posteriori variance factor |
| `c3q7.py` | Gravity-difference network | Weighted linear network; residuals and covariance |
| `c3q8.py` | Height estimation under alternative weights | Compares unweighted, distance-based, setup-count, and nominal-accuracy weighting |
| `c3q10.py` | Missile trajectory fitting | Weighted quadratic regression; comparison plot and saved image |
| `c3q11.py` | Gravity-network alternative formulation | Weighted parametric model; marked in the source as needing review |
| `c3q14.py` | Degree-19 polynomial fitting | Normal equations, ridge regularization, plots; also contains inactive experimental code |
| `c3q15.py` | Leveling-network height adjustment | Weighted parametric model; covariance, residuals, and variance factor |
| `c3q18.py` | Linear calibration/transformation | Estimates intercept and scale parameters |
| `c3q19.py` | Point positioning from three distances | Weighted nonlinear least squares with iterative linearization |
| `c3q20.py` | Point positioning from angles | Nonlinear iterative parametric model |
| `c3q21.py` | Triangle/network coordinate estimation | Weighted nonlinear angles and distance adjustment |

### Chapter 4 — Condition-Equation Models

| Script | Main example | Model/features |
| --- | --- | --- |
| `c4q1.py` | Leveling-network closure adjustment | Weighted linear condition model |
| `c4q2.py` | Equal cube-side observations | Condition adjustment and derived volumes |
| `c4q3.py` | Angle-sum constraints | Multiple linear condition equations |
| `c4q5.py` | Triangle-angle closure with mixed observations | Weighted condition model; coordinate calculation is not implemented |
| `c4q6.py` | Angular relation adjustment | Single linear condition |
| `c4q8.py` | Triangle closure | Equal-weight condition adjustment |
| `c4q9.py` | Equality constraints and product propagation | Adjustment plus variance propagation calculations |
| `c4q12.py` | Triangle/cosine-law constraint | Nonlinear iterative condition adjustment |
| `c4q13.py` | Repeated-value equality conditions | Linear condition adjustment |
| `c4q14.py` | Multi-angle network constraints | DMS reporting; source notes unexpectedly large corrections |

### Chapter 6 — Combined / Gauss–Helmert Models

| Script | Main example | Model/features |
| --- | --- | --- |
| `c6q1.py` | Two-dimensional similarity/complex transformation | Unknown transformation parameters and adjusted coordinate observations |
| `c6q2.py` | Plane fitting in three dimensions | Adjusts plane parameters and point coordinates |
| `c6q3.py` | Nonlinear curve relation `a*x = y^2` | Adjusts a parameter and both coordinate components |
| `c6q7.py` | Circle fitting | Estimates center and radius while adjusting point coordinates |
| `Makhzan.py` | Leveling network with one fixed benchmark | Combined model for unknown heights and observed height differences |

### Chapters 7 and 8 — Nonlinear Networks and Prior Information

| Script | Main example | Model/features |
| --- | --- | --- |
| `c7q1.py` | Coordinate estimation from distances and a geometric constraint | Unweighted nonlinear iterative adjustment |
| `c7q2.py` | Coordinate estimation from angles and a coordinate constraint | Unweighted nonlinear iterative adjustment |
| `c7q4.py` | Two-point network from distances, direction, and equal-height constraint | Weighted nonlinear adjustment |
| `c8q1.py` | Network adjustment with approximate coordinates as observations | Distances, direction, and weighted coordinate priors; currently performs one iteration |
| `c8q2.py` | Three-point angular-distance network | Weighted nonlinear adjustment with coordinate observations |
| `c8q3.py` | Distance network with strong coordinate priors | Weighted nonlinear adjustment |

### Additional and Experimental Files

| Script | Purpose |
| --- | --- |
| `midterm1400_s1.py` | Weighted adjustment of three cube-side measurements, including uncertainty |
| `s6_ex.py` | Detailed constrained weighted polynomial adjustment with a chi-square variance-factor test; much of the output is in Persian |
| `f3s14test.py` | Alternative degree-19 polynomial fit and condition-number demonstration |
| `sample_codes.py` | Combined scratch/reference file containing examples from Chapters 3, 4, 6, and 7 |
| `test.py` | Experimental nonlinear gravity-network adjustment |

## Adapting a Script to Your Survey

The examples use hard-coded observations so that the matrices and formulas are easy to inspect. A typical customization workflow is:

1. **Define the unknowns.** Decide which coordinates, heights, orientation parameters, transformation parameters, or physical quantities must be estimated.
2. **Enter observations with consistent units.** Keep all angles in either radians or degrees throughout each calculation. Trigonometric functions in NumPy and SymPy expect radians.
3. **Write the functional model.** Use `A` directly for a linear model or define symbolic `f`/`g` equations and form their Jacobian for a nonlinear model.
4. **Build the stochastic model.** Convert standard deviations to variances, assemble `C_l`, and compute `P = C_l^-1`. If only relative weights are known, document the reference variance used.
5. **Choose approximate values.** Nonlinear adjustment needs starting values close enough for the linearization to converge.
6. **Set a convergence test.** Check parameter corrections and, for a combined model, observation residuals. Also impose a maximum iteration count.
7. **Inspect the results.** Report adjusted unknowns, adjusted observations, residuals, covariance/standard deviations, degrees of freedom, and the a-posteriori variance factor.

A compact linear weighted adjustment pattern is:

```python
import numpy as np

observations = np.array([...], dtype=float).reshape(-1, 1)
design = np.array([...], dtype=float)
covariance_observations = np.diag([...])
weights = np.linalg.inv(covariance_observations)

normal_matrix = design.T @ weights @ design
unknowns = np.linalg.solve(
    normal_matrix,
    design.T @ weights @ observations,
)

residuals = design @ unknowns - observations
adjusted_observations = observations + residuals
cofactor_unknowns = np.linalg.inv(normal_matrix)

degrees_of_freedom = observations.shape[0] - unknowns.shape[0]
variance_factor = float(
    residuals.T @ weights @ residuals / degrees_of_freedom
)
covariance_unknowns = variance_factor * cofactor_unknowns
standard_deviations = np.sqrt(np.diag(covariance_unknowns))
```

For new work, `np.linalg.solve(N, n)` is generally preferable to explicitly calculating `np.linalg.inv(N) @ n`. It is clearer, typically faster, and usually more numerically stable. For rank-deficient or ill-conditioned systems, consider `np.linalg.lstsq`, QR decomposition, singular-value decomposition, or a properly defined datum constraint.

## Interpreting the Results

- **Residuals (`v`)** show the corrections applied to the observations under the sign convention used by a script. Most files use `v = A @ x_hat - l`.
- **Adjusted observations (`l_hat`)** are usually computed as `l + v`.
- **Covariance or cofactor matrix** describes the estimated precision and correlation of the unknowns. Check whether a script has included the reference or a-posteriori variance factor.
- **Standard deviation** is the square root of a covariance-matrix diagonal element.
- **Degrees of freedom** are commonly `n - u` for a full-rank parametric model, where `n` is the number of observations and `u` is the number of unknowns.
- **A-posteriori variance factor** is commonly `v.T @ P @ v / r`. A value near the assumed reference variance supports the stochastic model, but formal acceptance should use an appropriate statistical test.
- **Misclosure (`w`)** measures how far the unadjusted observations violate the functional or condition equations.
- **Convergence** only means the iterative corrections became small; it does not by itself prove that the model, datum, units, weights, or solution are correct.

## Units and Conventions

- Many angle observations are entered in degrees-minutes-seconds and converted to decimal degrees or radians.
- NumPy and SymPy trigonometric functions use radians.
- Distance and height units depend on the example and may be metres, millimetres, or unspecified textbook units.
- Standard deviations and covariance entries must use units consistent with their observations.
- Very small variances represent very strong stochastic constraints and may make a normal matrix ill-conditioned.
- A network must have a defined datum. Fixing a benchmark, holding coordinates, or adding valid datum constraints prevents rank deficiency.

## Known Limitations

- Inputs are embedded in source files; there is no command-line interface or external data-file format.
- Several scripts explicitly use matrix inversion for instructional transparency rather than best numerical practice.
- Output formats are not standardized across files.
- Some examples print the substitution dictionary from the last iteration instead of labeled adjusted results.
- `c3q11.py` is marked as possibly incorrect and requiring review.
- `c4q5.py` does not complete the coordinate-computation portion.
- `c4q14.py` is marked as producing suspiciously large corrections.
- `c8q1.py` currently executes only one linearization iteration.
- `c3q14.py`, `sample_codes.py`, and `test.py` include experimental or scratch code and should be read carefully before reuse.
- Some comments and outputs are in Persian.

## Validation Checklist

Before accepting an adjusted solution, verify:

- Observation equations and signs match the survey geometry.
- Matrix dimensions and ranks are correct.
- Angular and linear units are consistent.
- Variances—not standard deviations—are placed in covariance matrices.
- The weight convention is consistent throughout the calculation.
- The datum is sufficient but not overconstrained.
- Nonlinear iterations converge from more than one reasonable starting point.
- Adjusted observations satisfy the model or closure equations.
- Residual magnitudes are plausible for the instruments and field procedure.
- Covariance results include the intended variance factor.
- Statistical tests use the correct degrees of freedom and confidence level.

## Contributing

Contributions are welcome, particularly:

- Verified corrections to examples marked for review
- Clearer output labels and unit declarations
- Replacement of explicit inverses with stable solvers
- Reusable functions for common adjustment models
- Tests using independently verified textbook results
- CSV/JSON input support and command-line interfaces
- Additional surveying examples such as traverses, leveling networks, resection, intersection, and coordinate transformations

When contributing an example, document the mathematical model, observation units, covariance assumptions, initial values, convergence threshold, and an independently checked result.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
