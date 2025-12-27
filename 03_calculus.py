import numpy as np
import matplotlib.pyplot as plt

def trapezoidal_rule(func, a, b, n):
    """
    Approximates definite integral of func from a to b using Trapezoidal Rule with n subintervals.
    """
    h = (b - a) / n
    s = 0.5 * (func(a) + func(b))
    for i in range(1, n):
        s += func(a + i * h)
    return h * s

def simpsons_rule(func, a, b, n):
    """
    Approximates definite integral of func from a to b using Simpson's 1/3 Rule.
    n must be even.
    """
    if n % 2 != 0:
        raise ValueError("n must be even for Simpson's Rule")
    
    h = (b - a) / n
    s = func(a) + func(b)
    
    # Sum for odd indices (coeff 4)
    for i in range(1, n, 2):
        s += 4 * func(a + i * h)
        
    # Sum for even indices (coeff 2)
    for i in range(2, n, 2):
        s += 2 * func(a + i * h)
        
    return (h / 3) * s

if __name__ == "__main__":
    # Function to integrate: f(x) = sin(x)
    # Integral of sin(x) from 0 to pi is -cos(pi) - (-cos(0)) = 1 - (-1) = 2
    
    func = np.sin
    a = 0
    b = np.pi
    n = 10 # Number of intervals
    
    analytical_solution = 2.0
    
    print(f"Integrating sin(x) from {a} to {b:.4f} (Analytical = {analytical_solution})")
    print(f"Number of intervals (n): {n}")
    
    # Trapezoidal Rule
    res_trap = trapezoidal_rule(func, a, b, n)
    err_trap = abs(res_trap - analytical_solution)
    print(f"\nTrapezoidal Rule Result: {res_trap:.6f} (Error: {err_trap:.6f})")
    
    # Simpson's Rule
    res_simp = simpsons_rule(func, a, b, n)
    err_simp = abs(res_simp - analytical_solution)
    print(f"Simpson's Rule Result:   {res_simp:.6f} (Error: {err_simp:.6f})")
    
    print("\nNote: Simpson's rule is generally much more accurate for smooth functions.")
    
    # Convergence Study (Error vs n)
    print("\n--- Convergence Study ---")
    print(f"{'n':<5} {'Trap Error':<15} {'Simp Error':<15}")
    for n_test in [10, 20, 40, 80]:
        t = trapezoidal_rule(func, a, b, n_test)
        s = simpsons_rule(func, a, b, n_test)
        print(f"{n_test:<5} {abs(t-analytical_solution):<15.8f} {abs(s-analytical_solution):<15.8f}")
