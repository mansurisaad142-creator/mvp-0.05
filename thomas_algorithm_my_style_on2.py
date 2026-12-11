
def matrix_a():
    N = int(input("Enter dimensions: "))
    a = [float(input(f"Enter lower diagonal element [{i}][{i-1}]: ")) for i in range(N - 1)]
    b = [float(input(f"Enter diagonal element [{i}][{i}]: ")) for i in range(N)]
    c = [float(input(f"Enter upper diagonal element [{i}][{i+1}]: ")) for i in range(N - 1)]
    cols_b = int(input("Enter cols of matrix b: "))
    d = [[float(input(f"Enter right-hand side element [{i}{j}]: ")) for j in range(cols_b)] for i in range(N)]
    return a, b, c, d, N, cols_b



def forward_elimination(a, b, c, d, N):
  cols_b = len(d[0])
  for i in range(1, N):
    if b[i-1] == 0:
      raise ValueError("Zero pivot encountered")
    factor = a[i-1] / b[i-1]  # multiplier
    b[i] = b[i] - factor * c[i-1]
    for j in range(cols_b):
      d[i][j] = d[i][j] - factor * d[i-1][j]
  return b, d


def backward_substitution(b, c, d, N):
  cols_b = len(d[0])
  X_VECTORS = [[0.0] * cols_b for _ in range(N)]

  for col in range(cols_b):
    for i in range(N - 1, -1, -1):
      if b[i] == 0:
        raise ValueError("Zero pivot encountered")
      RHS = d[i][col]
      if i < N - 1:
        RHS = RHS - c[i] * X_VECTORS[i + 1][col]
      X_VECTORS[i][col] = RHS / b[i]

  return X_VECTORS


def print_result(X_VECTORS):
  rows = len(X_VECTORS)
  cols = len(X_VECTORS[0])

  for col in range(cols):
    print(f"\nSolution for RHS {col + 1}:")
    for row in range(rows):
      print(f"x[{row}] = {X_VECTORS[row][col]:.4f}")


def main():
  a, b, c, d, N, cols_b = matrix_a()
  b, d = forward_elimination(a, b, c, d, N)
  x_vec = backward_substitution(b, c, d, N)
  print_result(x_vec)


if __name__ == "__main__":
  main()
