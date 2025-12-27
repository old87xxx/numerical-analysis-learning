import numpy as np
import matplotlib.pyplot as plt

def f(x):
    """The function for which we want to find the root."""
    return x**3 - x - 2

def df(x):
    """The derivative of the function (for Newton-Raphson)."""
    return 3*x**2 - 1

def bisection_method(func, a, b, tol=1e-6, max_iter=100):
    """
    Finds root of func(x) in interval [a, b] using Bisection Method.
    """
    if func(a) * func(b) >= 0:
        print("Bisection method fails: f(a) and f(b) must have opposite signs.")
        return None

    print(f"\n--- Bisection Method (Interval: [{a}, {b}]) ---")
    print(f"{'Iter':<5} {'a':<10} {'b':<10} {'mid':<10} {'f(mid)':<10}")
    
    for i in range(max_iter):
        c = (a + b) / 2
        print(f"{i+1:<5} {a:<10.5f} {b:<10.5f} {c:<10.5f} {func(c):<10.5f}")
        
        if abs(func(c)) < tol or (b - a) / 2 < tol:
            print(f"Converged to root: {c:.6f} after {i+1} iterations.")
            return c
        
        if func(c) * func(a) < 0:
            b = c
        else:
            a = c
            
    print("Max iterations reached.")
    return c

def newton_raphson(func, dfunc, x0, tol=1e-6, max_iter=100):
    """
    Finds root of func(x) using Newton-Raphson method starting at x0.
    """
    print(f"\n--- Newton-Raphson Method (Start: {x0}) ---")
    print(f"{'Iter':<5} {'x':<10} {'f(x)':<10} {'df(x)':<10}")
    
    x = x0
    for i in range(max_iter):
        fx = func(x)
        dfx = dfunc(x)
        
        print(f"{i+1:<5} {x:<10.5f} {fx:<10.5f} {dfx:<10.5f}")
        
        if abs(fx) < tol:
            print(f"Converged to root: {x:.6f} after {i+1} iterations.")
            return x
        
        if dfx == 0:
            print("Derivative is zero. No solution found.")
            return None
            
        x = x - fx / dfx
        
    print("Max iterations reached.")
    return x

def plot_function(func, root, x_range=(-2, 3)):
    x = np.linspace(x_range[0], x_range[1], 400)
    y = func(x)
    
    plt.figure(figsize=(8, 6))
    plt.plot(x, y, label='f(x) = x^3 - x - 2')
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    
    if root is not None:
        plt.plot(root, func(root), 'ro', label=f'Root ≈ {root:.4f}')
        
    plt.grid(True)
    plt.legend()
    plt.title("Root Finding Visualization")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.savefig('root_finding_plot.png')
    print("\nPlot saved as 'root_finding_plot.png'")

if __name__ == "__main__":
    # Test Bisection
    root_bisect = bisection_method(f, 1, 2)
    
    # Test Newton-Raphson
    root_newton = newton_raphson(f, df, 1.5)
    
    # Visualization
    final_root = root_newton if root_newton is not None else root_bisect
    plot_function(f, final_root)
