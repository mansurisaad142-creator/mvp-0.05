def thomas_algorithm(dimensions, lower_diagonal, main_diagonal, upper_diagonal, rhs , cols_b):
    # forward elimination
    for i in range(1, dimensions):
        factor = lower_diagonal[i-1] / main_diagonal[i-1]
        main_diagonal[i] = main_diagonal[i] - factor * upper_diagonal[i-1]
        for j in range(cols_b):
            rhs[i][j] = rhs[i][j] - factor * rhs[i-1][j]

    # backward substitution
    for i in range(dimensions - 1, -1, -1):
        for j in range(cols_b):
            if i < dimensions - 1:
                rhs[i][j] = rhs[i][j] - upper_diagonal[i] * rhs[i+1][j]
            rhs[i][j] = rhs[i][j] / main_diagonal[i]
    
    return rhs

def print_result(rhs, dimensions, cols_b):
    print("The solution is:")
    for j in range(cols_b):
        print(f"\nSolution for RHS {j+1}:")
        for i in range(dimensions):
            print(f"x{i} = {rhs[i][j]:.4f}")

def calculate_error(rhs_orig, x, dimensions, cols_b):
    max_error = 0.0
    for j in range(cols_b):
        for i in range(dimensions):
            Ax = main_diagonal[i] * x[i][j]
            if i > 0:
                Ax = Ax + lower_diagonal[i-1] * x[i-1][j]
            if i < dimensions - 1:
                Ax = Ax + upper_diagonal[i] * x[i+1][j]
            error = abs(Ax - rhs_orig[i][j])
            if error > max_error:
                max_error = error
    print(f"\nMax error (|Ax - b|) = {max_error:.2e}")
    return max_error

def main():
    # Example usage
    dimensions = 5
    lower_diagonal = [1.0, 1.0, 1.0, 1.0]
    main_diagonal = [2.0, 2.0, 2.0, 2.0, 2.0]
    upper_diagonal = [1.0, 1.0, 1.0, 1.0]
    rhs = [[1.0, 2.0], [1.0, 2.0], [1.0, 2.0], [1.0, 2.0], [1.0, 2.0]]
    cols_b = 2
    
    thomas_algorithm(dimensions, lower_diagonal, main_diagonal, upper_diagonal, rhs, cols_b)
    print_result(rhs, dimensions, cols_b)
    calculate_error(rhs, rhs, dimensions, cols_b)

if __name__ == "__main__":
    main()


    
    