import numpy as np
import pytest
from steady_state_solver import solve_steady_state, analytic_solution, calculate_error

# same parameters jo main() mein use hote hain
L, k, q_dot, T_c, T_h, N = 1.0, 1.0, 1000.0, 0.0, 100.0, 100


def test_grid_shape():
    """x aur T dono N points ke hone chahiye, x 0 se L tak."""
    x, T = solve_steady_state(L, k, q_dot, T_c, T_h, N)
    assert len(x) == N
    assert len(T) == N
    assert x[0] == 0.0
    assert x[-1] == L


def test_boundary_conditions():
    """Boundary conditions sahi lagni chahiye — T[0]=T_c, T[-1]=T_h."""
    x, T = solve_steady_state(L, k, q_dot, T_c, T_h, N)
    assert T[0] == T_c
    assert T[-1] == T_h


def test_no_heat_generation_is_linear():
    """q_dot=0 pe heat equation linear hoti hai — midpoint = average."""
    x, T = solve_steady_state(L, k, 0.0, T_c, T_h, N)
    expected = T_c + (T_h - T_c) * x[N // 2] / L   # linear interpolation
    assert T[N // 2] == pytest.approx(expected, rel=1e-9)


def test_center_hotter_with_heat_generation():
    """Heat generation ke saath center sabse garam hona chahiye."""
    x, T = solve_steady_state(L, k, q_dot, T_c, T_h, N)
    assert T[N // 2] > T[0]
    assert T[N // 2] > T[-1]


def test_numerical_matches_analytical():
    """Numerical solution analytical se match karna chahiye (~1e-12 error)."""
    x, T_num = solve_steady_state(L, k, q_dot, T_c, T_h, N)
    T_ana = analytic_solution(x, L, k, q_dot, T_c, T_h)
    max_err, mean_err = calculate_error(T_num, T_ana)
    assert max_err < 1e-8
    assert mean_err < 1e-8


def test_calculate_error_zero_for_identical():
    """Same arrays ka error zero hona chahiye."""
    x = np.linspace(0, 1, 10)
    max_err, mean_err = calculate_error(x, x)
    assert max_err == 0.0
    assert mean_err == 0.0


# Run tests
# python -m pytest -v
