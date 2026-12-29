# ============================================================
# FILE : solver_steady_state.py
# KAAM : 1D steady-state heat equation with uniform heat generation
#        Finite difference method + Thomas algorithm
#
# PHYSICS:
#   Steady-state heat equation: d²T/dx² = -q_dot/k
#   Boundary conditions: T(0) = T_c, T(L) = T_h (Dirichlet)
#   
# NUMERICAL METHOD:
#   Central finite difference: d²T/dx² ≈ (T[i+1] - 2*T[i] + T[i-1]) / h²
#   This gives tridiagonal system:
#     T[i-1] - 2*T[i] + T[i+1] = -q_dot*h²/k
#
# EXPECTED RESULT:
#   Error ~1e-12 (central difference is exact for quadratic solutions)
# ============================================================

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend # iska matlab hai ki plot save ho jayega without showing it
import matplotlib.pyplot as plt
import thomas_algorithm_simple as ta
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages


def solve_steady_state(L, k, q_dot, T_c, T_h, N=100):
    """
    Solve 1D steady-state heat equation using finite difference method.
    
    Parameters:
    -----------
    L : float
        Length of the rod (m)
    k : float
        Thermal conductivity (W/(m·K))
    q_dot : float
        Heat generation rate per unit volume (W/m³)
    T_c : float
        Cold temperature at x=0 (K)
    T_h : float
        Hot temperature at x=L (K)
    N : int
        Number of grid points (default: 100)
    
    Returns:
    --------
    x : numpy array
        Position array (0 to L)
    T : numpy array
        Temperature distribution
    """
    # Create grid
    x = np.linspace(0, L, N)
    h = x[1] - x[0]  # Step size
    
    # Number of interior nodes (excluding boundaries)
    n_interior = N - 2
    
    # Initialize tridiagonal system arrays
    # For interior nodes: T[i-1] - 2*T[i] + T[i+1] = -q_dot*h²/k
    lower = [-1.0] * (n_interior - 1)  # Sub-diagonal (below main)
    main = [-2.0] * n_interior          # Main diagonal
    upper = [-1.0] * (n_interior - 1)  # Super-diagonal (above main)
    
    # RHS vector for interior nodes
    # From: T[i-1] - 2*T[i] + T[i+1] = -q_dot*h²/k
    # Rearranged: -T[i-1] + 2*T[i] - T[i+1] = q_dot*h²/k
    # We use: lower[i]*T[i] + main[i]*T[i+1] + upper[i]*T[i+2] = rhs[i]
    # So we need: -1*T[i-1] + 2*T[i] - 1*T[i+1] = q_dot*h²/k
    # This means we should multiply everything by -1:
    # T[i-1] - 2*T[i] + T[i+1] = -q_dot*h²/k
    
    # Actually, let's be more careful. The standard form is:
    # a[i]*T[i-1] + b[i]*T[i] + c[i]*T[i+1] = d[i]
    # For our equation: -1*T[i-1] + 2*T[i] - 1*T[i+1] = q_dot*h²/k
    # So: a = -1, b = 2, c = -1, d = q_dot*h²/k
    
    lower = [1.0] * (n_interior - 1)   # Coefficient of T[i-1]
    main = [-2.0] * n_interior          # Coefficient of T[i]
    upper = [1.0] * (n_interior - 1)   # Coefficient of T[i+1]
    
    # RHS for interior nodes: -q_dot*h²/k
    rhs = [[-q_dot * h**2 / k] for _ in range(n_interior)]
    
    # Handle boundary conditions (Dirichlet)
    # T[0] = T_c, T[N-1] = T_h
    # For first interior node (i=1): T[0] is known
    # Equation: T[0] - 2*T[1] + T[2] = -q_dot*h²/k
    # => -2*T[1] + T[2] = -q_dot*h²/k - T_c
    # => -2*T[1] + T[2] = -q_dot*h²/k - T_c
    
    # Adjust RHS for first interior node
    rhs[0][0] = rhs[0][0] - T_c  # Move T_c to RHS
    
    # For last interior node (i=N-2): T[N-1] is known
    # Equation: T[N-3] - 2*T[N-2] + T[N-1] = -q_dot*h²/k
    # => T[N-3] - 2*T[N-2] = -q_dot*h²/k - T_h
    
    # Adjust RHS for last interior node
    rhs[-1][0] = rhs[-1][0] - T_h  # Move T_h to RHS
    
    # Solve using Thomas algorithm
    # Note: thomas_algorithm expects dimensions, lower, main, upper, rhs, cols_b
    # Our system has n_interior equations
    T_interior = ta.thomas_algorithm(n_interior, lower, main, upper, rhs, 1)
    
    # Extract solution (rhs is modified in-place, so we get the solution)
    T_solution = [row[0] for row in T_interior]
    
    # Combine with boundary conditions
    T = np.zeros(N)
    T[0] = T_c      # Cold boundary
    T[-1] = T_h     # Hot boundary
    T[1:-1] = T_solution  # Interior solution
    
    return x, T


def analytic_solution(x, L, k, q_dot, T_c, T_h):
    """
    Analytical solution for steady-state heat equation.
    T(x) = T_c + (T_h - T_c)*(x/L) + (q_dot/(2*k))*x*(L - x)
    """
    return T_c + (T_h - T_c)*(x/L) + (q_dot/(2*k))*x*(L - x)


def compare_solutions(x, T_numerical, T_analytical):
    """
    Compare numerical and analytical solutions.
    Returns max error and mean error.
    """
    error = np.abs(T_numerical - T_analytical)
    max_error = np.max(error)
    mean_error = np.mean(error)
    return max_error, mean_error


def plot_comparison(x, T_numerical, T_analytical, L, k, q_dot, T_c, T_h):
    """
    Plot numerical vs analytical solutions.
    """
    plt.figure(figsize=(12, 5))
    
    # Subplot 1: Temperature distribution
    plt.subplot(1, 2, 1)
    plt.plot(x, T_numerical, 'b-o', label='Numerical (Thomas)', markersize=4)
    plt.plot(x, T_analytical, 'r--', label='Analytical', linewidth=2)
    plt.xlabel('Position x (m)')
    plt.ylabel('Temperature T (K)')
    plt.title('Steady State Temperature Distribution')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Subplot 2: Error
    plt.subplot(1, 2, 2)
    error = np.abs(T_numerical - T_analytical)
    plt.semilogy(x, error, 'g-', linewidth=2)
    plt.xlabel('Position x (m)')
    plt.ylabel('Error |T_num - T_ana|')
    plt.title('Numerical Error (log scale)')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('steady_state_comparison.png', dpi=150)
    # plt.show()  # Commented out to avoid blocking
#=====================================================================================
# pdf plotting
#=====================================================================================
def save_results(x, T_numerical, T_analytical, N):
    """
    Save results to CSV file and PDF table (4 pages).
    """
    # Step 1: DataFrame banana — har node ka x, T_num, T_ana, error
    df = pd.DataFrame({
        'x': x,
        'T_numerical': T_numerical,
        'T_analytical': T_analytical,
        'error': np.abs(T_numerical - T_analytical)
    })

    # Step 2: CSV file mein save karo
    df.to_csv('steady_state_results.csv', index=True)
    print("Results saved to 'steady_state_results.csv'")

    # Step 3: PDF settings — har page pe 25 rows
    rows_per_page = 25
    total_pages = int(np.ceil(len(df) / rows_per_page))  # 100/25 = 4 pages

    # Step 4: PDF file open karo (with block — khatam hone pe auto-close)
    with PdfPages('results_table.pdf') as pdf:
        # Step 5: Har page ke liye loop
        for page in range(total_pages):
            # Is page ki rows nikaalo (page 0: rows 0-24, page 1: rows 25-49, ...)
            chunk = df.iloc[page * rows_per_page : (page + 1) * rows_per_page]

            # Naya blank page banao (A4 portrait size)
            fig, ax = plt.subplots(figsize=(11, 8.5))
            ax.axis('off')  # Axes ka border/scale hide karo — sirf table dikhega

            # Har row ko formatted string mein convert karo (taaki table mein clean dikhe)
            cell_text = [
                [
                    f"{row['x']:.4f}",            # x — 4 decimal places
                    f"{row['T_numerical']:.6f}", # numerical T — 6 decimals
                    f"{row['T_analytical']:.6f}",# analytical T — 6 decimals
                    f"{row['error']:.2e}"        # error — scientific notation
                ]
                for _, row in chunk.iterrows()  # chunk ki har row pe loop
            ]

            # Table draw karo center mein
            table = ax.table(
                cellText=cell_text,   # actual data
                colLabels=['x (m)', 'T_numerical (K)', 'T_analytical (K)', 'error'],  # header row
                loc='center',         # page ke center mein
                cellLoc='center'      # har cell ka text center aligned
            )
            table.auto_set_font_size(False)  # auto font off — manually set karenge
            table.set_fontsize(10)           # font size 10
            table.scale(1, 1.5)              # rows ko thoda stretch karo taaki fit ho

            # Page title — "Page 1/4" jaisa dynamic
            ax.set_title(f'Steady State Results — Page {page + 1}/{total_pages} (N={N})',
                         fontsize=14, pad=20)

            # Ye page PDF mein add karo
            pdf.savefig(fig)

            # Figure close karo — memory free (warna 4 figures memory mein atak jaayenge)
            plt.close(fig)

    print("PDF saved to 'results_table.pdf'")


#=====================================================================================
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
    
    # Compare
    print("\nComparing solutions...")
    max_error, mean_error = compare_solutions(x, T_numerical, T_analytical)
    print(f"Max error: {max_error:.2e}")
    print(f"Mean error: {mean_error:.2e}")
    
    # Check if error is ~1e-12
    if max_error < 1e-10:
        print("[OK] Error is ~1e-12 (as expected for central difference)")
    else:
        print("[WARNING] Error is larger than expected")
    
    # Plot
    print("\nGenerating plots...")
    plot_comparison(x, T_numerical, T_analytical, L, k, q_dot, T_c, T_h)
    print("[OK] Plots saved to steady_state_comparison.png")

    save_results(x, T_numerical, T_analytical, N)
    
    plt.close('all')  # Close all figures to free memory
    
if __name__ == "__main__":
    main()
