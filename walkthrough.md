# Numerical Analysis Learning Verification

I have successfully created and verified 4 Python modules covering key numerical analysis topics.

## Modules Implemented

### 1. Root Finding (`01_root_finding.py`)
- **Methods**: Bisection, Newton-Raphson.
- **Verification**: Found root for $f(x) = x^3 - x - 2$.
- **Result**: `1.521380` (Newton converged in 3 iterations).

![Root Finding Visualization](/home/old87xxx/.gemini/antigravity/brain/8c0f6506-70b2-406f-a70f-b34d43d592cb/root_finding_plot.png)

### 2. Linear Algebra (`02_linear_algebra.py`)
- **Methods**: Gaussian Elimination (from scratch).
- **Verification**: Solved $Ax = b$ for a 3x3 system.
- **Result**: Custom implementation matched `numpy.linalg.solve` exactly.

### 3. Calculus (`03_calculus.py`)
- **Methods**: Trapezoidal Rule, Simpson's Rule.
- **Verification**: Integrated $\sin(x)$ from $0$ to $\pi$.
- **Result**: Simpson's rule error was $\approx 0.0001$ vs Trapezoidal $\approx 0.016$ for $n=10$.

### 4. ODE Simulations (`04_ode_simulation.py`)
- **Methods**: Euler's Method, Runge-Kutta 4 (RK4).
- **Verification**: Simulated Simple Harmonic Oscillator over 20 seconds.
- **Observation**: RK4 maintained stability, while Euler's method showed significant energy drift.

![ODE Simulation](/home/old87xxx/.gemini/antigravity/brain/8c0f6506-70b2-406f-a70f-b34d43d592cb/ode_simulation_plot.png)

## Next Steps
- You can run any script using: `.venv/bin/python <script_name>.py`
- Modify the functions within the scripts to experiment with different equations.
