# Learning Numerical Analysis Plan

## Goal Description
Create a structured learning path for Numerical Analysis using Python. The goal is to build a set of educational scripts that demonstrate key algorithms for simulation and scientific computing.

## User Review Required
- **Format Preference**: I am proposing Python scripts (`.py`) for better version control and execution. **Let me know if you strongly prefer Jupyter Notebooks (`.ipynb`).**
- **Libraries**: I will use `numpy` for calculations and `matplotlib` for visualization.

## Proposed Changes

### Project Structure (New Files)
I will create a modular directory structure in `/home/old87xxx/projects/numerical-analysis`:

#### [NEW] [01_root_finding.py](file:///home/old87xxx/projects/numerical-analysis/01_root_finding.py)
- **Goal**: Solve non-linear equations $f(x) = 0$.
- **Content**: Implement Bisection and Newton-Raphson methods.
- **Simulation**: Find the roots of a polynomial or transcendental function.

#### [NEW] [02_linear_algebra.py](file:///home/old87xxx/projects/numerical-analysis/02_linear_algebra.py)
- **Goal**: Solve systems of linear equations $Ax = b$.
- **Content**: Gaussian Elimination (from scratch) and comparison with `numpy.linalg.solve`.

#### [NEW] [03_calculus.py](file:///home/old87xxx/projects/numerical-analysis/03_calculus.py)
- **Goal**: Numerical integration.
- **Content**: Trapezoidal Rule and Simpson's Rule.
- **Experiment**: Calculate the area under a curve.

#### [NEW] [04_ode_simulation.py](file:///home/old87xxx/projects/numerical-analysis/04_ode_simulation.py)
- **Goal**: Simulate dynamic systems.
- **Content**: Euler's Method and Runge-Kutta 4th Order (RK4).
- **Experiment**: Simulate a simple harmonic oscillator (pendulum) or predator-prey model.

## Verification Plan

### Automated Verification
- I will run each script using `python <script_name>.py`.
- Correctness will be verified by printing results (error vs analytical solutions).
- Visual verification: Scripts will generate plot images (e.g., `root_finding_plot.png`, `ode_simulation.png`) which I will verify exist.
