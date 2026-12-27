import thomas_algorithm_simple as ta
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for headless environments
import matplotlib.pyplot as plt

#=====================================================
# Planning
# Goal: Solve 1D steady-state heat equation with uniform heat generation
# Equation: d²T/dx² = -q_dot/k
# Boundary conditions: T(0) = T_c, T(L) = T_h (Dirichlet)
# Method: Central finite difference + Thomas algorithm
# Expected: Error ~1e-12 (central difference exact for quadratic)
#=====================================================


def solve_steady_state(L, k, q_dot, T_c, T_h, N=100):
    """
    Solve 1D steady-state heat equation using finite difference method.
    
    Parameters:
    -----------
    L : float - Length of rod (m)
    k : float - Thermal conductivity (W/(m·K))
    q_dot : float - Heat generation rate (W/m³)
    T_c : float - Cold temperature at x=0 (K)
    T_h : float - Hot temperature at x=L (K)
    N : int - Number of grid points (default: 100)
    
    Returns:
    --------
    x : numpy array - Position array (0 to L)
    T : numpy array - Temperature distribution
    """
    # Create grid: N points from 0 to L
    x = np.linspace(0, L, N)
    h = x[1] - x[0]  # Step size between nodes
    
    # Number of interior nodes (excluding boundaries)
    n_interior = N - 2
    
    #=====================================================
    # Build tridiagonal system for interior nodes
    # Equation: T[i-1] - 2*T[i] + T[i+1] = -q_dot*h²/k
    # Standard form: a*T[i-1] + b*T[i] + c*T[i+1] = d
    # So: a=1, b=-2, c=1, d=-q_dot*h²/k
    #=====================================================
    lower = [1.0] * (n_interior - 1)   # Coefficient of T[i-1]
    main = [-2.0] * n_interior          # Coefficient of T[i]
    upper = [1.0] * (n_interior - 1)   # Coefficient of T[i+1]
    
    # RHS for interior nodes: -q_dot*h²/k
    rhs = [[-q_dot * h**2 / k] for _ in range(n_interior)]
    
    #=====================================================
    # Handle boundary conditions (Dirichlet)
    # T[0] = T_c, T[N-1] = T_h
    # For first interior node: T_c is known, move to RHS
    # For last interior node: T_h is known, move to RHS
    #=====================================================
    rhs[0][0] = rhs[0][0] - T_c   # First interior node: subtract T_c
    # humne last part rhs me se known value T_c ko minus kar diya
    rhs[-1][0] = rhs[-1][0] - T_h # Last interior node: subtract T_h
    # humne last part rhs me se known value T_h ko minus kar diya
    
    #=====================================================
    # Solve tridiagonal system using Thomas algorithm
    # Thomas algorithm modifies rhs in-place and returns solution
    #=====================================================
    T_interior = ta.thomas_algorithm(n_interior, lower, main, upper, rhs, 1)
    
    # Extract solution values from rhs (2D array -> 1D list)
    T_solution = [row[0] for row in T_interior]
    
    #=====================================================
    # Combine boundary conditions with interior solution
    # T[0] = T_c (cold boundary)
    # T[1:-1] = interior solution
    # T[-1] = T_h (hot boundary)
    #=====================================================
    T = np.zeros(N)   # pehle ek 0 element wala array banaya
    T[0] = T_c           # Cold boundary  fir bola first wala ko t_c ke barabar kar diya
    T[-1] = T_h          # Hot boundary  fir bola last wala ko t_h ke barabar kar diya
    T[1:-1] = T_solution # Interior nodes  fir bola bich wala ko t_solution ke barabar kar diya
    
    return x, T


def analytic_solution(x, L, k, q_dot, T_c, T_h):
    """
    Analytical solution for steady-state heat equation.
    T(x) = T_c + (T_h - T_c)*(x/L) + (q_dot/(2*k))*x*(L - x)
    """
    return T_c + (T_h - T_c)*(x/L) + (q_dot/(2*k))*x*(L - x)


def calculate_error(T_numerical, T_analytical):
    """
    Calculate max and mean error between numerical and analytical solutions.
    """
    error = np.abs(T_numerical - T_analytical)
    max_error = np.max(error)
    mean_error = np.mean(error)
    return max_error, mean_error


def plot_comparison(x, T_numerical, T_analytical, L, k, q_dot, T_c, T_h):
    """
    Plot numerical vs analytical solutions and error.
    """
    plt.figure(figsize=(12, 5))
    
    # Left plot: Temperature distribution
    plt.subplot(1, 2, 1)
    plt.plot(x, T_numerical, 'b-o', label='Numerical (Thomas)', markersize=4)
    plt.plot(x, T_analytical, 'r--', label='Analytical', linewidth=2)
    plt.xlabel('Position x (m)')
    plt.ylabel('Temperature T (K)')
    plt.title('Steady State Temperature Distribution')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Right plot: Error (log scale)
    plt.subplot(1, 2, 2)
    error = np.abs(T_numerical - T_analytical)
    plt.semilogy(x, error, 'g-', linewidth=2)
    plt.xlabel('Position x (m)')
    plt.ylabel('Error |T_num - T_ana|')
    plt.title('Numerical Error (log scale)')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('steady_state_comparison.png', dpi=150)
    # plt.show()  # Commented to avoid blocking


def main():
    """
    Main function to run Week 3 demonstration.
    """
    # Parameters
    L = 1.0        # Length (m)
    k = 1.0        # Thermal conductivity (W/(m·K))
    q_dot = 1000.0 # Heat generation (W/m³)
    T_c = 0.0      # Cold temperature (K)
    T_h = 100.0    # Hot temperature (K)
    N = 100        # Number of grid points
    
    print("=" * 60)
    print("WEEK 3: 1D Steady-State Heat Equation")
    print("=" * 60)
    print(f"Parameters:")
    print(f"  L = {L} m")
    print(f"  k = {k} W/(m·K)")
    print(f"  q_dot = {q_dot} W/m³")
    print(f"  T_c = {T_c} K")
    print(f"  T_h = {T_h} K")
    print(f"  N = {N} grid points")
    print()
    
    # Solve numerically
    print("Solving numerically using Thomas algorithm...")
    x, T_numerical = solve_steady_state(L, k, q_dot, T_c, T_h, N)
    print("[OK] Numerical solution completed")
    
    # Analytical solution
    print("Computing analytical solution...")
    T_analytical = analytic_solution(x, L, k, q_dot, T_c, T_h)
    print("[OK] Analytical solution completed")
    
    # Compare solutions
    print("\nComparing solutions...")
    max_error, mean_error = calculate_error(T_numerical, T_analytical)
    print(f"Max error: {max_error:.2e}")
    print(f"Mean error: {mean_error:.2e}")
    
    # Check if error is ~1e-12
    if max_error < 1e-10:
        print("[OK] Error is ~1e-12 (as expected for central difference)")
    else:
        print("[WARNING] Error is larger than expected")
    
    # Plot results
    print("\nGenerating plots...")
    plot_comparison(x, T_numerical, T_analytical, L, k, q_dot, T_c, T_h)
    print("[OK] Plots saved to steady_state_comparison.png")
    plt.close('all')  # Close all figures
    
    # Print sample values
    print("\nSample temperature values:")
    print(f"{'x':>8} {'T_numerical':>15} {'T_analytical':>15} {'Error':>15}")
    print("-" * 55)
    for i in range(0, N, 10):
        print(f"{x[i]:8.3f} {T_numerical[i]:15.6f} {T_analytical[i]:15.6f} "
              f"{abs(T_numerical[i] - T_analytical[i]):15.2e}")
    
    

if __name__ == "__main__":
    main()
