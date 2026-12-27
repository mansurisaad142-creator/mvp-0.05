import thomas_algorithm_simple as ta
import numpy as np
import matplotlib.pyplot as plt

#=====================================================
# Planning
# we are going to solve the steady state temperature distribution in a 1D rod with uniform heat generation
# step 1 : make a 
#=====================================================


def solve_steady_state(L, k, q_dot, T_c, T_h):
    # Implement the steady state temperature distribution calculation
    # using the Thomas algorithm
    # k is thermal conductivity
    # q_dot is heat generation rate
    # T_c is cold temperature
    # T_h is hot temperature
     # standard equation is d²T/dx² + q_dot/k = 0 or  K * d²T/dx² + q_dot = 0
     # d²T/dx² = T[i+1] - 2*T[i] + T[i-1] / h^2    # i is node  and h is step size gap between nodes 

     #1D steady state with uniform heat generation
     # dirichlet boundary conditions

     x = np.linspace(0, L, 100)
     h = x[1] - x[0]
     interior_nodes = 100 - 2
     lower = [-1.0] * (interior_nodes - 1)
     main = [2.0] * interior_nodes
     upper = [-1.0] * (interior_nodes - 1)
     
     rhs = [[-q_dot * h**2 / k] for _ in range(interior_nodes)]

     T[0] = T_c   # Cold boundary condition
     T[-1] = T_h  # Hot boundary condition

     T_interior = ta.thomas_algorithm(interior_nodes, lower, main, upper, rhs, 1)
     T_solution = [row[0] for _ in range(T_interior)]
     return T_interior , T_solution


def compare_analytical_numerical(L, k, q_dot, T_c, T_h):
    T_analytical = lambda x: T_c + (T_h - T_c) * x / L + q_dot * x * (L - x) / (2 * k)
    return T_analytical


def error(T_numerical, T_analytical):
    return np.max(np.abs(T_numerical - T_analytical))

def plot_temperature_distribution(x, T_numerical, T_analytical):
    plt.figure(figsize=(12,5))
    #=====================================================  
    plt.subplot(1, 2, 1)
    plt.plot(x, T_numerical, 'b-o', label='Numerical')
    plt.plot(x, T_analytical, 'r--', label='Analytical')
    plt.xlabel('Position x (m)')
    plt.ylabel('Temperature T (°C)')
    plt.title('Temperature Distribution Comparison')
    plt.grid(True)
    plt.legend()
    plt.show()
    #=====================================================  
    
    plt.subplot(1, 2, 2)
    error = np.abs(T_numerical - T_analytical)
    plt.semilogy(x, error, 'g-', linewidth=2)
    plt.xlabel('Position x (m)')
    plt.ylabel('Error |T_num - T_ana|')
    plt.title('Numerical Error (log scale)')
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('steady_state_comparison.png', dpi=150)
    plt.show()

def  main():
    solve_steady_state(1.0, 1.0, 1.0, 0.0, 100.0)
    compare_analytical_numerical(1.0, 1.0, 1.0, 0.0, 100.0)
    error(1.0, 1.0)
    plot_temperature_distribution(1.0, 1.0, 1.0)


if __name__ == "__main__":
    main()

         
   