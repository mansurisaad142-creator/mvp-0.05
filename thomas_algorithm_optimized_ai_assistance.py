
import random 
import time
class thomas_solver:
    def __init__(self):
        pass

def get_input():
    dimensions = int(input("Enter the number of equations: "))
    lower_diagonal = [float(input(f"enter lower diagonal element [{i+1}][{i}]: ")) for i in range(dimensions - 1)]
    main_diagonal = [float(input(f"enter main diagonal element [{i}][{i}]: ")) for i in range(dimensions)]
    upper_diagonal = [float(input(f"enter upper diagonal element [{i}][{i+1}]: ")) for i in range(dimensions - 1)]
    cols_b = int(input("Enter cols of matrix b: "))
    rhs = [[float(input(f"enter right-hand side element [{i}][{j}]: ")) for j in range(cols_b)] for i in range(dimensions)]
    return lower_diagonal, main_diagonal, upper_diagonal, rhs, dimensions, cols_b


def forward_elimination(lower_diagonal, main_diagonal, upper_diagonal, rhs, dimensions, cols_b):
    start = time.perf_counter()
    for i in range(1, dimensions):
        factor = lower_diagonal[i-1] / main_diagonal[i-1]
        main_diagonal[i] = main_diagonal[i] - factor * upper_diagonal[i-1]
        for j in range(cols_b):
            rhs[i][j] = rhs[i][j] - factor * rhs[i-1][j]
    
    return lower_diagonal, main_diagonal, upper_diagonal, rhs, dimensions, cols_b , start


def backward_substitution(lower_diagonal, main_diagonal, upper_diagonal, rhs, dimensions, cols_b, start):
    
    for i in range(dimensions - 1, -1, -1):
        for j in range(cols_b):
            if i < dimensions - 1:
                rhs[i][j] = rhs[i][j] - upper_diagonal[i] * rhs[i+1][j]
            rhs[i][j] = rhs[i][j] / main_diagonal[i]
    end=time.perf_counter()
    
    return lower_diagonal, main_diagonal, upper_diagonal, rhs, dimensions, cols_b, start, end   


def print_result(lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b):
    print("The solution is:")
    for j in range(cols_b):
        print(f"\nSolution for RHS {j+1}:")
        for i in range(N):
            print(f"x{i} = {rhs[i][j]:.4f}")


def calculate_error(lower_diagonal, main_diagonal, upper_diagonal, rhs_orig, x, N, cols_b, start, end):
    max_error = 0.0
    for j in range(cols_b):
        for i in range(N):
            Ax = main_diagonal[i] * x[i][j]
            if i > 0:
                Ax = Ax + lower_diagonal[i-1] * x[i-1][j]
            if i < N - 1:
                Ax = Ax + upper_diagonal[i] * x[i+1][j]
            error = abs(Ax - rhs_orig[i][j])
            if error > max_error:
                max_error = error
    print(f"\nMax error (|Ax - b|) = {max_error:.2e}")
    print(f"Execution time: {end - start:.6f} seconds")
    return max_error


def main():
    lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b = get_input()
    orig_lower, orig_main, orig_upper, orig_rhs = lower_diagonal[:], main_diagonal[:], upper_diagonal[:], [row[:] for row in rhs]
    lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b, start = forward_elimination(lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b)
    lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b, start, end = backward_substitution(lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b, start)
    print_result(lower_diagonal, main_diagonal, upper_diagonal, rhs, N, cols_b)
    calculate_error(orig_lower, orig_main, orig_upper, orig_rhs, rhs, N, cols_b, start, end)


if __name__ == "__main__":
    main()
