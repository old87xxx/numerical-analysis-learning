import numpy as np
import matplotlib.pyplot as plt

def euler_method(f, t0, y0, t_end, h):
    """
    Solves ODE y' = f(t, y) using Euler's Method.
    Returns (t, y) arrays.
    """
    t_values = np.arange(t0, t_end + h, h)
    y_values = np.zeros((len(t_values), len(y0)))
    y_values[0] = y0
    
    for i in range(len(t_values) - 1):
        y_values[i+1] = y_values[i] + h * f(t_values[i], y_values[i])
        
    return t_values, y_values

def rk4_method(f, t0, y0, t_end, h):
    """
    Solves ODE y' = f(t, y) using Runge-Kutta 4th Order (RK4).
    Returns (t, y) arrays.
    """
    t_values = np.arange(t0, t_end + h, h)
    y_values = np.zeros((len(t_values), len(y0)))
    y_values[0] = y0
    
    for i in range(len(t_values) - 1):
        t = t_values[i]
        y = y_values[i]
        
        k1 = f(t, y)
        k2 = f(t + h/2, y + h*k1/2)
        k3 = f(t + h/2, y + h*k2/2)
        k4 = f(t + h, y + h*k3)
        
        y_values[i+1] = y + (h/6) * (k1 + 2*k2 + 2*k3 + k4)
        
    return t_values, y_values

def harmonic_oscillator(t, y):
    """
    System of ODEs for Simple Harmonic Oscillator:
    x' = v
    v' = -k/m * x
    
    y = [x, v]
    """
    k = 1.0  # Spring constant
    m = 1.0  # Mass
    
    x, v = y
    dxdt = v
    dvdt = -(k/m) * x
    
    return np.array([dxdt, dvdt])

def analytical_solution(t, x0, v0, k=1.0, m=1.0):
    omega = np.sqrt(k/m)
    # x(t) = A cos(omega*t) + B sin(omega*t)
    # x(0) = x0 => A = x0
    # v(0) = v0 => B = v0/omega
    return x0 * np.cos(omega*t) + (v0/omega) * np.sin(omega*t)

if __name__ == "__main__":
    # Parameters
    t0 = 0
    t_end = 20
    h = 0.1  # Step size
    y0 = np.array([1.0, 0.0])  # Initial conditions: x=1, v=0
    
    # Solve using Euler
    t_euler, y_euler = euler_method(harmonic_oscillator, t0, y0, t_end, h)
    
    # Solve using RK4
    t_rk4, y_rk4 = rk4_method(harmonic_oscillator, t0, y0, t_end, h)
    
    # Analytical Solution for comparison
    x_exact = analytical_solution(t_rk4, y0[0], y0[1])
    
    # Visualization
    plt.figure(figsize=(10, 6))
    
    # Plot Position (x)
    plt.plot(t_euler, y_euler[:, 0], 'r--', label='Euler Method', alpha=0.7)
    plt.plot(t_rk4, y_rk4[:, 0], 'g-', label='runge-Kutta 4 (RK4)', linewidth=2, alpha=0.7)
    plt.plot(t_rk4, x_exact, 'k:', label='Exact Solution', linewidth=1.5, alpha=0.8)
    
    plt.title("Simple Harmonic Oscillator Simulation")
    plt.xlabel("Time (t)")
    plt.ylabel("Position (x)")
    plt.legend()
    plt.grid(True)
    
    plt.savefig('ode_simulation_plot.png')
    print("Plot saved as 'ode_simulation_plot.png'")
    
    # Error Analysis at final time
    x_euler_final = y_euler[-1, 0]
    x_rk4_final = y_rk4[-1, 0]
    x_exact_final = x_exact[-1]
    
    print(f"\nFinal Position (t={t_end}):")
    print(f"Exact: {x_exact_final:.6f}")
    print(f"Euler: {x_euler_final:.6f} (Error: {abs(x_euler_final - x_exact_final):.6f})")
    print(f"RK4:   {x_rk4_final:.6f} (Error: {abs(x_rk4_final - x_exact_final):.6f})")
    
    print("\nObservation: Euler's method drifts (energy not conserved), while RK4 is very accurate.")
